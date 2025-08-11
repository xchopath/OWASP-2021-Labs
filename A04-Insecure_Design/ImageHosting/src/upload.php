<?php
if ($_SERVER['REQUEST_METHOD'] === 'POST' && isset($_FILES['file'])) {
    $target_dir = "uploads/";
    $target_file = $target_dir . basename($_FILES["file"]["name"]);

    if (move_uploaded_file($_FILES["file"]["tmp_name"], $target_file)) {
        echo "File uploaded: <a href='$target_file'>" . htmlspecialchars($_FILES["file"]["name"]) . "</a>";
    } else {
        echo "Upload failed.";
    }
} else {
    echo "Invalid request.";
}
?>
