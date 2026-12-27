<!doctype html><html <?php language_attributes(); ?>><head><meta charset="<?php bloginfo('charset'); ?>"><meta name="viewport" content="width=device-width,initial-scale=1"><?php wp_head(); ?></head>
<body <?php body_class(); ?>><?php wp_body_open(); ?><header class="site-header"><div class="wrap header-in"><a class="brand" href="<?php echo esc_url(home_url('/')); ?>">أحمس <span>Ahmos</span></a>
<nav class="main-nav"><?php wp_nav_menu(['theme_location'=>'primary','fallback_cb'=>false]); ?></nav>
<?php if(function_exists('WC') && WC()->cart): ?><a class="btn alt" href="<?php echo esc_url(wc_get_cart_url()); ?>">السلة (<?php echo esc_html(WC()->cart->get_cart_contents_count()); ?>)</a><?php endif; ?>
</div></header><main>
