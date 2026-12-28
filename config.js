// Set the verified WhatsApp number here before publishing. Country code and digits only.
const businessNumber = "";
const destinations = ["Kerala","Goa","Jaipur"];
const validNumber = n => /^[1-9][0-9]{7,14}$/.test(n);
const chatLink = (n,msg) => 'https://wa.me/'+n+'?text='+encodeURIComponent(msg);
