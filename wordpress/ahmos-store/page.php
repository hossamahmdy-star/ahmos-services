<?php get_header(); ?><section class="wrap section"><?php while(have_posts()):the_post(); ?><h1><?php the_title(); ?></h1><?php the_content(); endwhile; ?></section><?php get_footer(); ?>
