<?php
if ($_SERVER['REQUEST_METHOD'] === 'POST' && isset($_POST['url'])) {
    $url = $_POST['url'];
    $content = @file_get_contents($url);
    if ($content === false) {
        echo "Failed to fetch URL.";
        exit;
    }

    $filename = basename(parse_url($url, PHP_URL_PATH));
    $save_path = "uploads/" . $filename;
    file_put_contents($save_path, $content);

    echo "Fetched: <a href='$save_path'>$filename</a>";
} else {
    echo "Invalid request.";
}
?>
