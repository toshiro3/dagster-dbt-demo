select
    id as user_id,
    name,
    email,
    created_at::date as created_at
from {{ ref('raw_users') }}