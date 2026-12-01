// Spam protection: email addresses and phone numbers are stored reversed in data attributes
// and turned into links here in the browser, so simple crawlers can't read them.
document.addEventListener("DOMContentLoaded", function () {
  var reverse = function (text) { return text.split("").reverse().join(""); };

  document.querySelectorAll("[data-em-user]").forEach(function (element) {
    var address = reverse(element.dataset.emUser) + "@" + reverse(element.dataset.emDomain);
    var link = document.createElement("a");
    link.href = "mailto:" + address;
    link.textContent = address;
    element.replaceChildren(link);
  });

  document.querySelectorAll("[data-tel]").forEach(function (element) {
    var link = document.createElement("a");
    link.href = "tel:" + reverse(element.dataset.tel);
    link.textContent = reverse(element.dataset.telDisplay);
    element.replaceChildren(link);
  });
});
