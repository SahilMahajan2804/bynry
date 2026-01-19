from flask import jsonify, request
from sqlalchemy.exc import IntegrityError
from decimal import Decimal

@app.route('/api/products', methods=['POST'])
def create_product():
    # 1. Input validation
    if not request.json:
        return jsonify({"error": "No JSON data provided"}), 400
    
    data = request.json
    
    # Check required fields
    required_fields = ['name', 'sku', 'price', 'warehouse_id']
    for field in required_fields:
        if field not in data:
            return jsonify({"error": f"Missing required field: {field}"}), 400
    
    # Validate SKU uniqueness
    existing_product = Product.query.filter_by(sku=data['sku']).first()
    if existing_product:
        return jsonify({"error": "SKU already exists"}), 409
    
    # Verify warehouse exists
    warehouse = Warehouse.query.get(data['warehouse_id'])
    if not warehouse:
        return jsonify({"error": "Warehouse not found"}), 404
    
    # 2. Use transaction management for atomicity
    try:
        # Convert price to Decimal for financial precision
        price = Decimal(str(data['price']))
        
        # Create new product with explicit warehouse
        product = Product(
            name=data['name'],
            sku=data['sku'],
            price=price,
            warehouse_id=data['warehouse_id']
        )
        
        db.session.add(product)
        db.session.flush()  # Get the product ID without committing yet
        
        # Update inventory count (only if initial_quantity is provided)
        initial_quantity = data.get('initial_quantity', 0)
        if initial_quantity is not None:
            inventory = Inventory(
                product_id=product.id,
                warehouse_id=data['warehouse_id'],
                quantity=initial_quantity
            )
            
            db.session.add(inventory)
        
        # Single commit for all operations
        db.session.commit()
        
        return jsonify({
            "message": "Product created", 
            "product_id": product.id
        }), 201
        
    except IntegrityError as e:
        db.session.rollback()
        return jsonify({"error": "Database integrity error occurred"}), 409
        
    except Exception as e:
        db.session.rollback()
        # In production, log the actual error but don't expose to client
        return jsonify({"error": "Failed to create product"}), 500