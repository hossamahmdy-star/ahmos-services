<?php
if (!defined('ABSPATH')) exit;
function ahmos_store_setup(){
 load_theme_textdomain('ahmos-store', get_template_directory().'/languages');
 add_theme_support('title-tag'); add_theme_support('post-thumbnails'); add_theme_support('custom-logo');
 add_theme_support('html5',['search-form','comment-form','comment-list','gallery','caption','style','script']);
 add_theme_support('woocommerce'); add_theme_support('wc-product-gallery-zoom'); add_theme_support('wc-product-gallery-lightbox'); add_theme_support('wc-product-gallery-slider');
 register_nav_menus(['primary'=>__('القائمة الرئيسية','ahmos-store'),'footer'=>__('قائمة التذييل','ahmos-store')]);
}
add_action('after_setup_theme','ahmos_store_setup');
function ahmos_store_assets(){ wp_enqueue_style('ahmos-store',get_stylesheet_uri(),[],'1.0.0'); }
add_action('wp_enqueue_scripts','ahmos_store_assets');
add_filter('woocommerce_enqueue_styles',function($s){ return $s; });
function ahmos_service_order_shortcode(){
 if(!isset($_POST['ahmos_service_nonce']) || !wp_verify_nonce(sanitize_text_field(wp_unslash($_POST['ahmos_service_nonce'])),'ahmos_service_order')) return '';
 $name=sanitize_text_field(wp_unslash($_POST['ahmos_name']??'')); $phone=sanitize_text_field(wp_unslash($_POST['ahmos_phone']??''));
 $service=sanitize_text_field(wp_unslash($_POST['ahmos_service']??'')); $details=sanitize_textarea_field(wp_unslash($_POST['ahmos_details']??''));
 if($name===''||$phone===''||$service==='') return '<p class="notice">من فضلك أكمل الاسم ورقم الهاتف والخدمة.</p>';
 $to=get_option('admin_email'); $subject='طلب خدمة أحمس: '.$service;
 $body="الاسم: $name\nالهاتف: $phone\nالخدمة: $service\nالتفاصيل:\n$details";
 return wp_mail($to,$subject,$body) ? '<p class="notice">تم استلام طلبك. سنراجع التفاصيل والسعر قبل التنفيذ.</p>' : '<p class="notice">تعذر إرسال الطلب من الخادم. تواصل عبر واتساب.</p>';
}
add_shortcode('ahmos_service_form',function(){
 ob_start(); echo ahmos_service_order_shortcode(); ?>
 <form class="service-form" method="post">
  <?php wp_nonce_field('ahmos_service_order','ahmos_service_nonce'); ?>
  <label>الاسم<input required name="ahmos_name" type="text" autocomplete="name"></label>
  <label>رقم الهاتف / واتساب<input required name="ahmos_phone" type="tel" autocomplete="tel"></label>
  <label>الخدمة<select required name="ahmos_service"><option value="">اختر خدمة</option><option>إعلان 30 ثانية — 150 جنيه</option><option>فيديو كمية حتى 10 ثواني — 250 جنيه</option><option>5 تصميمات — 300 جنيه</option><option>نسخة سلامة للشركة — 1999 جنيه</option></select></label>
  <label>تفاصيل الطلب<textarea name="ahmos_details" rows="5"></textarea></label>
  <button class="btn" type="submit">إرسال طلب الخدمة</button>
  <small>السعر تقديري ويتأكد قبل التنفيذ. لا دفع داخل هذا النموذج.</small>
 </form><?php return ob_get_clean();
});
