/* zahav: in-page navigation + Formspree enquiry form */
(function () {
  function ready(fn) {
    if (document.readyState === "loading") {
      document.addEventListener("DOMContentLoaded", fn);
    } else {
      fn();
    }
  }

  ready(function () {
    /* 1. In-page anchors: scroll without touching the URL, so the router's
          loader (which needs the Convex backend) never re-runs. */
    document.addEventListener("click", function (ev) {
      var a = ev.target.closest ? ev.target.closest('a[href^="#"]') : null;
      if (!a) return;
      var id = a.getAttribute("href").slice(1);
      if (!id) return;
      var target = document.getElementById(id);
      if (!target) return;
      ev.preventDefault();
      target.scrollIntoView({ behavior: "smooth", block: "start" });
    });

    /* 2. Enquiry form: submit to Formspree over AJAX, keeping the existing
          design and the same friendly validation the React form used. */
    var form = document.querySelector("form");
    if (!form) return;

    var ENDPOINT = "https://formspree.io/f/xaeozezg";
    var PROJECT_TYPES = ["Business Website", "MLM Software", "E-commerce",
      "CRM & ERP System", "Custom Web Application", "Website Redesign & UI/UX",
      "Not sure yet"];
    var BUDGETS = ["Under \u20b91 lakh", "\u20b91\u20133 lakh", "\u20b93\u20137 lakh",
      "\u20b97 lakh and above", "Not sure yet"];
    var LIMITS = { fullName: 100, email: 200, phone: 25, requirements: 4000, requirementsMin: 10 };
    var EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    var PHONE_RE = /^\+?[\d\s\-()]+$/;

    var submitBtn = form.querySelector('button[type="submit"]');
    var btnLabel = submitBtn ? submitBtn.textContent : null;

    /* Same rules and messages as the original Ux() validator. */
    function validate(data) {
      var errors = {};
      var name = (data.fullName || "").trim();
      var email = (data.email || "").trim();
      var phone = (data.phone || "").trim();
      var req = (data.requirements || "").trim();
      var digits = phone.replace(/\D/g, "");
      if (name.length < 2) errors.fullName = "Please enter your full name.";
      else if (name.length > LIMITS.fullName) errors.fullName = "Name is too long.";
      if (!EMAIL_RE.test(email) || email.length > LIMITS.email)
        errors.email = "Please enter a valid email address.";
      if (!PHONE_RE.test(phone) || digits.length < 7 || digits.length > 15 || phone.length > LIMITS.phone)
        errors.phone = "Please enter a valid phone number.";
      if (PROJECT_TYPES.indexOf(data.projectType) === -1)
        errors.projectType = "Please choose a project type.";
      if (req.length < LIMITS.requirementsMin)
        errors.requirements = "Please share a little more about your project.";
      else if (req.length > LIMITS.requirements)
        errors.requirements = "Please keep this under 4,000 characters.";
      if (BUDGETS.indexOf(data.budget) === -1)
        errors.budget = "Please choose an estimated budget.";
      return errors;
    }

    function showErrors(errors) {
      Object.keys(errors).forEach(function (name) {
        var field = form.elements[name];
        if (!field) return;
        var wrap = field.closest('[data-slot="field"]');
        if (wrap) wrap.setAttribute("data-invalid", "true");
        field.setAttribute("aria-invalid", "true");
        var container = wrap || field.parentNode;
        var msg = container.querySelector(".field-error-msg");
        if (!msg) {
          msg = document.createElement("p");
          msg.className = "field-error-msg text-sm text-destructive";
          msg.setAttribute("role", "alert");
          container.appendChild(msg);
        }
        msg.textContent = errors[name];
      });
    }

    function clearErrors() {
      Array.prototype.forEach.call(form.querySelectorAll(".field-error-msg"), function (m) {
        m.remove();
      });
      Array.prototype.forEach.call(form.querySelectorAll('[aria-invalid="true"]'), function (el) {
        el.removeAttribute("aria-invalid");
      });
      Array.prototype.forEach.call(form.querySelectorAll('[data-slot="field"][data-invalid="true"]'), function (w) {
        w.setAttribute("data-invalid", "false");
      });
    }

    function noteEl() {
      var note = document.getElementById("form-status-note");
      if (!note) {
        note = document.createElement("p");
        note.id = "form-status-note";
        note.setAttribute("role", "status");
        note.setAttribute("aria-live", "polite");
        note.style.cssText = "margin-top:1rem;font-size:.875rem;line-height:1.5;"
          + "padding:.75rem 1rem;border-radius:.5rem";
        form.appendChild(note);
      }
      return note;
    }

    var WHATSAPP = "https://wa.me/919818217233?text=Hi%20Zahav%20Team%2C%20I%27m%20interested%20in%20your%20services.%20I%27d%20like%20to%20discuss%20my%20project%20requirements.%20Could%20you%20please%20share%20more%20details%3F";

    function showError(message) {
      var note = noteEl();
      note.style.color = "#f0c674";
      note.style.border = "1px solid rgba(212,169,79,.4)";
      note.style.background = "rgba(212,169,79,.08)";
      note.innerHTML = "";
      note.appendChild(document.createTextNode(message + " "));
      var a = document.createElement("a");
      a.href = WHATSAPP;
      a.target = "_blank";
      a.rel = "noopener noreferrer";
      a.style.cssText = "color:#f0c674;text-decoration:underline;font-weight:600";
      a.textContent = "Reach the team on WhatsApp instead";
      note.appendChild(a);
      note.appendChild(document.createTextNode("."));
    }

    function showSuccess() {
      var note = noteEl();
      note.style.color = "#7fd1a0";
      note.style.border = "1px solid rgba(127,209,160,.4)";
      note.style.background = "rgba(127,209,160,.08)";
      note.textContent = "Thank you \u2014 your enquiry has been sent. The Zahav team " +
        "will be in touch to discuss the next steps.";
    }

    form.addEventListener("submit", function (ev) {
      ev.preventDefault();
      ev.stopPropagation();
      if (form.getAttribute("data-submitting") === "true") return;
      clearErrors();

      var data = {
        fullName: form.elements.fullName ? form.elements.fullName.value : "",
        email: form.elements.email ? form.elements.email.value : "",
        phone: form.elements.phone ? form.elements.phone.value : "",
        projectType: form.elements.projectType ? form.elements.projectType.value : "",
        requirements: form.elements.requirements ? form.elements.requirements.value : "",
        budget: form.elements.budget ? form.elements.budget.value : ""
      };

      var errors = validate(data);
      if (Object.keys(errors).length) {
        showErrors(errors);
        var firstKey = Object.keys(errors)[0];
        if (form.elements[firstKey] && form.elements[firstKey].focus)
          form.elements[firstKey].focus();
        return;
      }

      form.setAttribute("data-submitting", "true");
      if (submitBtn) {
        submitBtn.disabled = true;
        submitBtn.textContent = "Submitting\u2026";
      }

      var body = new FormData(form);
      body.append("_subject", "New Zahav Project Enquiry");

      fetch(ENDPOINT, {
        method: "POST",
        body: body,
        headers: { "Accept": "application/json" }
      }).then(function (res) {
        return res.json().then(function (json) {
          return { ok: res.ok, json: json };
        }).catch(function () {
          return { ok: res.ok, json: null };
        });
      }).then(function (result) {
        if (result.ok) {
          form.reset();
          clearErrors();
          showSuccess();
        } else {
          showError("Sorry, your enquiry could not be sent right now. Please try again.");
        }
      }).catch(function () {
        showError("Sorry, your enquiry could not be sent right now. Please try again.");
      }).then(function () {
        form.removeAttribute("data-submitting");
        if (submitBtn) {
          submitBtn.disabled = false;
          submitBtn.textContent = btnLabel;
        }
      });
    });
  });
})();
