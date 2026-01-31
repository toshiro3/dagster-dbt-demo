select
    u.user_id,
    u.name,
    count(o.order_id) as total_orders,
    sum(o.amount) as total_amount
from {{ ref('stg_users') }} u
left join {{ ref('stg_orders') }} o on u.user_id = o.user_id
group by u.user_id, u.name