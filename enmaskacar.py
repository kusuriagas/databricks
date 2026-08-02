
-- 1. Se crea la función de máscara
CREATE FUNCTION mascara_email(email STRING)
RETURN CASE WHEN is_account_group_member('rrhh_group') THEN email
            ELSE '****@****.com' END;

-- 2. Se aplica la máscara a la columna de la tabla en Unity Catalog
ALTER TABLE clientes 
ALTER COLUMN email SET MASK mascara_email;



--otra forma
%sql
CREATE OR REPLACE FUNCTION bank.safebox.mask_card(val STRING)
RETURN CASE 
    -- Si el usuario es administrador, ve el dato original
    WHEN IS_ACCOUNT_GROUP_MEMBER('admins') THEN val
    -- Para cualquier otro usuario, se enmascaran los primeros dígitos
    ELSE CONCAT('XXXX-XXXX-XXXX-', RIGHT(val, 4))
END;

%sql
ALTER TABLE bank.safebox.clients 
ALTER COLUMN credit_card SET TAGS ('pii' = 'credit_card');


%sql
CREATE POLICY banking_policy ON SCHEMA bank.safebox
COLUMN MASK bank.safebox.mask_card
TO financial_analysts EXCEPT admin
FOR TABLES
MATCH COLUMNS has_tag_value('pii', 'credit_card') AS cc
ON COLUMN cc;




