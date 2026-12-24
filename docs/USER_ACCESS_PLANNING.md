# Keesha Mortgage Vault (KMV)
## User and Access Plan

### Document Information

| Field         | Details                                            |
| :------------ | :------------------------------------------------- |
| Project Name  | Keesha Mortgage Vault (KMV)                        |
| Project Phase | Week 1 – Project Planning                          |
| Technology    | Python 3, Django 5.1                               |
| Document Type | User and Access Planning                           |
| Status        | Planning – Access controls are not yet implemented |

---

## 1. Purpose and Scope

Keesha Mortgage Vault (KMV) is a mortgage guidance platform designed to help customers explore mortgage options and access mortgage-related services through a single website.

The platform will provide the following customer capabilities:

| Capability           | Description                                      |
| :------------------- | :----------------------------------------------- |
| Mortgage services    | Explore available mortgage services and options. |
| Repayment calculator | Estimate monthly mortgage repayments.            |
| Customer account     | Register and securely sign in.                   |
| Mortgage requests    | Submit and track mortgage requests.              |
| Consultations        | Book consultations with mortgage professionals.  |
| Documents            | Upload and manage mortgage-related documents.    |
| Enquiries            | Submit questions and receive assistance.         |

The platform will also provide administrative functionality to manage customers, staff members, mortgage options, consultations, enquiries, and document workflows.

**Purpose of this document:** This document defines the planned user roles, account information, page visibility, access permissions, and security boundaries before implementation.

This is a planning document. It does not indicate that authentication or access controls have already been implemented.

---

## 2. User Roles and Responsibilities

| User Type         | Main Responsibilities                                                 | Access Boundary                                  |
| :---------------- | :-------------------------------------------------------------------- | :----------------------------------------------- |
| Anonymous Visitor | Browse public pages; calculate repayments; send general enquiries.    | Public pages only; no customer records.          |
| Customer          | Manage profile; request consultations; submit requests; upload files. | Own profile, requests, bookings, and files only. |
| Staff Member      | Handle assigned enquiries, consultations, and authorized documents.   | Assigned records and granted permissions only.   |
| Administrator     | Manage accounts, permissions, mortgage options, and website content.  | Administrative access as authorized.             |

Administrative and superuser access should be restricted to trusted personnel.

---

## 3. Account Information Requirements

The platform will collect the information required to identify users, authenticate accounts and provide mortgage services.

### 3.1 Customer Account Information

| Field               | Description                                             | Requirement        |
| :------------------ | :------------------------------------------------------ | :----------------- |
| Full Name           | Customer's complete name.                               | Required           |
| Email Address       | Used for communication and account identification.      | Required           |
| Phone Number        | Used to contact customers about their requests.         | Required           |
| Password            | Used to authenticate the customer.                      | Required           |
| Confirm Password    | Used to verify the password during registration.        | Registration only  |
| Residential Address | Customer's residential address.                         | When required      |
| Date of Birth       | May be needed for identity or eligibility verification. | Only when required |

| Security Requirement  | Control                                                                  |
| :-------------------- | :----------------------------------------------------------------------- |
| Password storage      | Use Django's password-hashing system; never store plaintext passwords.   |
| Email sign-in         | Enforce unique email addresses if email is used as the login identifier. |
| Password confirmation | Use only for registration validation; do not store it.                   |
| Personal information  | Protect customer data from unauthorized access.                          |

### 3.2 Staff Account Information

| Field          | Description                                               | Requirement |
| :------------- | :-------------------------------------------------------- | :---------- |
| Full Name      | Identifies the staff member.                              | Required    |
| Work Email     | Used for account communication and sign-in.               | Required    |
| Employee ID    | Internal staff identification number.                     | If required |
| Account Status | Determines whether the staff account is active.           | Required    |
| Groups         | Defines the staff member's assigned role.                 | Required    |
| Permissions    | Determines which operations the staff member can perform. | Required    |
| Password       | Used for authentication.                                  | Required    |

| Security Requirement | Control                                                              |
| :------------------- | :------------------------------------------------------------------- |
| Account provisioning | Staff accounts must be created or approved by administrators.        |
| Account status       | Prevent inactive accounts from authenticating.                       |
| Staff authorization  | Use Django Groups and Permissions to control staff access.           |
| Password management  | Use Django authentication; do not implement custom password storage. |

### 3.3 Administrator Account Information

| Field          | Description                                                       |
| :------------- | :---------------------------------------------------------------- |
| Full Name      | Identifies the administrator.                                     |
| Email Address  | Used for administrative communication and account identification. |
| Username       | Used for authentication where applicable.                         |
| Password       | Secure authentication credential managed by Django.               |
| Account Status | Determines whether the administrator account is active.           |
| Permissions    | Defines administrative access rights.                             |

Administrator accounts must be restricted to authorized personnel.

---

## 4. Access Control Matrix

The following matrix defines which activities each user type can perform.

| Feature / Capability           | Anonymous | Customer      | Staff              | Administrator |
| :----------------------------- | :-------: | :-----------: | :----------------: | :-----------: |
| View Home Page                 |    Yes    |      Yes      |        Yes         |      Yes      |
| View About Page                |    Yes    |      Yes      |        Yes         |      Yes      |
| View Mortgage Options          |    Yes    |      Yes      |        Yes         |      Yes      |
| Use Mortgage Calculator        |    Yes    |      Yes      |        Yes         |      Yes      |
| Register Account               |    Yes    |       No      |         No         |       No      |
| Sign In / Sign Out             |    Yes    |      Yes      |        Yes         |      Yes      |
| Access Customer Dashboard      |     No    |  Own Account  |         No         | As Authorized |
| View Customer Profile          |     No    |  Own Profile  |         No         | As Authorized |
| Update Customer Profile        |     No    |  Own Profile  |         No         | As Authorized |
| Create Mortgage Request        |     No    |      Yes      |         No         | As Authorized |
| View Mortgage Requests         |     No    |  Own Requests | Assigned Requests  |      Yes      |
| Update Mortgage Request Status |     No    |       No      | Assigned Requests  |      Yes      |
| Upload Documents               |     No    | Own Documents |   As Authorized    |      Yes      |
| View Uploaded Documents        |     No    | Own Documents |   As Authorized    |      Yes      |
| Book Consultations             |     No    |      Yes      |   As Authorized    |      Yes      |
| Manage Consultations           |     No    |  Own Bookings | Assigned Bookings  |      Yes      |
| Submit General Enquiry         |    Yes    |      Yes      |        Yes         |      Yes      |
| Manage Enquiries               |     No    | Own Enquiries | Assigned Enquiries |      Yes      |
| Manage Customer Accounts       |     No    |       No      |         No         |      Yes      |
| Manage Staff Accounts          |     No    |       No      |         No         |      Yes      |
| Manage Mortgage Options        |     No    |       No      |         No         |      Yes      |
| Manage Website Content         |     No    |       No      |         No         |      Yes      |
| Manage Permissions             |     No    |       No      |         No         |      Yes      |

**Note:** Staff permissions depend on assigned responsibilities. Customers must never be able to access another customer's private records.

---

## 5. Page and Feature Access Requirements

This section identifies which website pages are public and which require authentication or additional permissions.

| Page / Feature       | Access Type     | Access Rules                                                                           |
| :------------------- | :-------------- | :------------------------------------------------------------------------------------- |
| Home Page            | Public          | Accessible to everyone.                                                                |
| About Page           | Public          | No login required.                                                                     |
| Services Page        | Public          | Displays mortgage services.                                                            |
| Mortgage Options     | Public          | Visitors can explore available options.                                                |
| Mortgage Calculator  | Public          | Visitors can estimate repayments.                                                      |
| Contact Page         | Public          | Visitors can view company contact details.                                             |
| General Enquiry Form | Public          | Visitors and registered customers can submit enquiries.                                |
| Registration Page    | Public          | New customers can create accounts.                                                     |
| Login Page           | Public Entry    | Users can authenticate their accounts.                                                 |
| Password Recovery    | Public Entry    | Users can request account recovery.                                                    |
| Customer Dashboard   | Protected       | Accessible to authenticated customers and authorized administrators.                   |
| Customer Profile     | Protected       | Customers can manage only their own profiles.                                          |
| Mortgage Requests    | Protected       | Customers see their own requests; staff see assigned requests.                         |
| Consultation Booking | Protected       | Customers can create and manage their own bookings.                                    |
| Document Management  | Protected       | Customers access their own documents; authorized staff can review permitted documents. |
| Staff Dashboard      | Staff Protected | Accessible to authorized staff members.                                                |
| Admin Dashboard      | Admin Protected | Accessible to authorized administrators.                                               |
| Account Management   | Admin Protected | Administrators manage customer and staff accounts.                                     |
| Mortgage Management  | Admin Protected | Administrators manage mortgage options and related information.                        |

---

## 6. Authentication and Authorization Flow

KMV will use Django's authentication and authorization functionality to control access to protected resources.

### 6.1 Authentication Flow

Authentication verifies the identity of the person accessing the website.

| Step | Authentication Action                                                  |
| ---: | :--------------------------------------------------------------------- |
|    1 | A visitor opens the website.                                           |
|    2 | The visitor selects the Login option.                                  |
|    3 | The user enters their email/username and password.                     |
|    4 | Django verifies the credentials.                                       |
|    5 | If the credentials are correct, the user is authenticated.             |
|    6 | The user is redirected to the appropriate dashboard or requested page. |

### 6.2 Authorization Flow

Authorization determines which resources and operations an authenticated user is allowed to access.

| Step | Authorization Check                                                                  |
| ---: | :----------------------------------------------------------------------------------- |
|    1 | A user requests a protected page or action.                                          |
|    2 | Django checks whether the user is authenticated.                                     |
|    3 | The application identifies the user's role.                                          |
|    4 | Django checks the required permissions.                                              |
|    5 | The application verifies record ownership or staff assignment where applicable.      |
|    6 | Access is granted if all required checks pass.                                       |
|    7 | Otherwise, redirect the user to sign-in or return an appropriate forbidden response. |

### 6.3 Authentication vs Authorization

| Authentication                        | Authorization                                                                 |
| :------------------------------------ | :---------------------------------------------------------------------------- |
| Verifies who the user is.             | Determines what the user can access.                                          |
| Uses login credentials.               | Uses roles and permissions.                                                   |
| Example: Customer logs in.            | Example: Customer accesses only their own documents.                          |
| Happens during identity verification. | Checked when accessing protected resources and performing restricted actions. |

### 6.4 Access Control Flow Diagram

```text
             User Visits Website
                     |
                     v
              Request Received
                     |
                     v
               Is Page Public?
                /         \
              Yes          No
               |            |
               v            v
          Allow Access   Is User Logged In?
                           /       \
                         No         Yes
                         |           |
                         v           v
                    Redirect    Check Role &
                    to Login    Permissions
                                    |
                                    v
                             Check Ownership /
                                Assignment
                                    |
                                    v
                             Access Decision
                              /          \
                           Allow         Deny
                             |             |
                             v             v
                         Show Page     Forbidden
```

**Important:** Access checks must be implemented on the server. Hiding buttons or links in the frontend does not provide real security.

---

## 7. Security and Privacy Requirements

Since KMV handles customer information and potentially sensitive financial documents, security must be considered during development.

| Security Area          | Requirement                                                                                                     |
| :--------------------- | :-------------------------------------------------------------------------------------------------------------- |
| Authentication         | Use Django authentication and password hashing.                                                                 |
| Password Security      | Never store passwords in plaintext.                                                                             |
| Authorization          | Apply server-side permission checks to protected pages and actions.                                             |
| Record Ownership       | Customers must access only their own records.                                                                   |
| Staff Permissions      | Use Django Groups, Permissions and assignment-based restrictions.                                               |
| Administrator Security | Restrict administrative access to authorized accounts.                                                          |
| CSRF Protection        | Keep Django CSRF protection enabled for forms.                                                                  |
| Session Security       | Configure secure session settings, especially for production.                                                   |
| File Upload Security   | Validate file types, file sizes and uploaded content.                                                           |
| Document Privacy       | Store sensitive customer documents outside publicly served directories and serve them through authorized views. |
| Data Minimization      | Collect only information required for business operations.                                                      |
| Audit Logging          | Record important administrative and document-access activities where appropriate.                               |
| Error Handling         | Avoid exposing passwords, private information or internal system details in error messages.                     |

---

## 8. Django Application Responsibilities

The project will be divided into Django applications. Each application will handle a specific part of the website.

| Django Application | Responsibility                       | Example Functionality                                    |
| :----------------- | :----------------------------------- | :------------------------------------------------------- |
| `public`           | Public website pages.                | Home, About, Services, Contact.                          |
| `accounts`         | User accounts and authentication.    | Registration, Login, Logout, Customer Profiles.          |
| `mortgages`        | Mortgage-related functionality.      | Mortgage Options, EMI Calculator, Mortgage Requests.     |
| `consultations`    | Consultation booking and scheduling. | Appointment Requests, Booking Management.                |
| `documents`        | Customer document management.        | Upload, View, Review Documents.                          |
| `enquiries`        | Customer questions and enquiries.    | Enquiry Submission, Enquiry Management.                  |
| `dashboard`        | User dashboards.                     | Customer Dashboard, Staff Dashboard.                     |
| `core`             | Common shared functionality.         | Shared utilities, common helpers and base functionality. |

**Administrative functionality:** Django's built-in administration site can be used for authorized administrative operations. A separate custom admin interface can be developed if required.

---

## 9. Implementation Plan

The following implementation approach will be followed during future development.

| No. | Implementation Item   | Planned Approach                                                                                           |
| --: | :-------------------- | :--------------------------------------------------------------------------------------------------------- |
|   1 | User Model            | Decide whether to use Django's default User model or create a custom user model before initial migrations. |
|   2 | Customer Registration | Implement registration using Django authentication.                                                        |
|   3 | Customer Login        | Implement secure login and logout.                                                                         |
|   4 | Customer Profiles     | Create and manage customer profile information.                                                            |
|   5 | Staff Accounts        | Create staff accounts through authorized administrative processes.                                         |
|   6 | Role Management       | Use Django Groups and Permissions.                                                                         |
|   7 | Protected Pages       | Apply authentication and permission checks.                                                                |
|   8 | Record Ownership      | Filter database queries using the authenticated user's identity.                                           |
|   9 | Staff Assignments     | Restrict staff members to assigned work and authorized records.                                            |
|  10 | Document Security     | Implement secure upload, validation and authorized document access.                                        |
|  11 | Admin Management      | Restrict account and website management operations.                                                        |
|  12 | Testing               | Test access rules for anonymous visitors, customers, staff and administrators.                             |

---

## 10. Access Control Testing Plan

Before considering access control complete, the following scenarios should be tested.

| No. | Test Scenario                                           | Expected Result                                |
| --: | :------------------------------------------------------ | :--------------------------------------------- |
|   1 | Anonymous visitor opens the Home Page.                  | Page opens successfully.                       |
|   2 | Anonymous visitor opens the Customer Dashboard.         | Redirected to Login.                           |
|   3 | Customer logs in with valid credentials.                | Login succeeds.                                |
|   4 | Customer opens their own profile.                       | Profile is displayed.                          |
|   5 | Customer attempts to access another customer's profile. | Access is denied.                              |
|   6 | Customer uploads a document.                            | Document is saved securely.                    |
|   7 | Customer attempts to view another customer's document.  | Access is denied.                              |
|   8 | Staff member opens assigned enquiries.                  | Assigned enquiries are displayed.              |
|   9 | Staff member attempts to access an unassigned enquiry.  | Access is denied unless separately authorized. |
|  10 | Unauthorized customer opens the Admin Dashboard.        | Access is denied.                              |
|  11 | Administrator manages customer accounts.                | Operation succeeds if permission is granted.   |
|  12 | Inactive user attempts to log in.                       | Authentication is rejected.                    |

---

## 11. Important Technical Considerations

| No. | Technical Consideration  | Requirement                                                                                                                      |
| --: | :----------------------- | :------------------------------------------------------------------------------------------------------------------------------- |
|   1 | Django User Model        | Decide whether email-based login is required. Django's default User model does not enforce unique email addresses automatically. |
|   2 | Custom User Model        | If required, configure `AUTH_USER_MODEL` before creating the initial database migrations.                                        |
|   3 | Password Management      | Use Django's built-in password management; do not implement custom password storage.                                             |
|   4 | Permissions              | Use Django Groups and model permissions to organize staff responsibilities.                                                      |
|   5 | Customer Data Protection | Verify record ownership on the server; do not rely only on user-submitted IDs.                                                   |
|   6 | Document Protection      | Do not expose sensitive documents through unrestricted public media URLs.                                                        |
|   7 | Placeholder Views        | Add authentication and authorization checks before placeholder routes handle real customer information.                          |
|   8 | Testing                  | Test both allowed and denied access scenarios during implementation.                                                             |

---

## 12. Conclusion

The User and Access Plan establishes the roles, responsibilities and access boundaries for Keesha Mortgage Vault.

The platform will support anonymous visitors, registered customers, authorized staff members and administrators.

Each user type will receive access according to its responsibilities. Customer information and mortgage-related documents will be protected through Django authentication, authorization, record ownership checks and appropriate security measures.

This document provides the foundation for implementing secure user management and access control throughout the future development of the Keesha Mortgage Vault website.

**Document Status:** Week 1 – Planning Completed.  
**Implementation Status:** Authentication and authorization will be developed in subsequent project phases.