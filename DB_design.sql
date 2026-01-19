COMPANY {
        int id PK
        string name
        string address
        timestamp created_at
    }
    
    WAREHOUSE {
        int id PK
        int company_id FK
        string name
        string address
        boolean is_active
        timestamp created_at
    }
    
    PRODUCT {
        int id PK
        string name
        string sku UK
        decimal price
        string description
        string product_type
        boolean is_bundle
        timestamp created_at
        timestamp updated_at
    }
    
    INVENTORY {
        int id PK
        int product_id FK
        int warehouse_id FK
        int quantity
        int reorder_threshold
        timestamp updated_at
        UNIQUE(product_id, warehouse_id)
    }
    
    SUPPLIER {
        int id PK
        string name
        string contact_email
        string phone
        string address
        timestamp created_at
    }
    
    PRODUCT_SUPPLIER {
        int id PK
        int product_id FK
        int supplier_id FK
        string supplier_sku
        decimal supplier_price
        int lead_time_days
        timestamp created_at
    }
    
    PRODUCT_BUNDLE {
        int id PK
        int parent_product_id FK
        int child_product_id FK
        int quantity
        timestamp created_at
    }
    
    INVENTORY_TRANSACTION {
        int id PK
        int product_id FK
        int warehouse_id FK
        string transaction_type
        int quantity_change
        string reason
        timestamp created_at
        int reference_id
    }