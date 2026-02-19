// This ensures that the page has loaded completely
document.addEventListener('DOMContentLoaded' , () => {
  console.log("Script Loaded Successfully");

})



function copyToClipboard(text){
    navigator.clipboard.writeText(text);
    alert("Copied: " + text);
}

function confirmDelete(){
  return confirm("Sure to Delete this image");
}

