SET DEFINE OFF;

INSERT INTO BRANCH_STORE VALUES ('STR01', 'PetStore Shah Alam HQ', 'Main flagship store with full veterinary & grooming wing', 'Seksyen 7, Shah Alam, Selangor');
INSERT INTO BRANCH_STORE VALUES ('STR02', 'PetStore Subang Jaya', 'Urban pet adoption and boutique grooming center', 'SS15, Subang Jaya, Selangor');
INSERT INTO BRANCH_STORE VALUES ('STR03', 'PetStore Bangsar', 'Premium pet care and specialty exotic habitats', 'Telawi, Bangsar, Kuala Lumpur');
INSERT INTO BRANCH_STORE VALUES ('STR04', 'PetStore Johor Bahru', 'Southern regional pet supply and adoption hub', 'Mount Austin, Johor Bahru, Johor');

INSERT INTO HABITAT VALUES ('HAB01', 'Climate-controlled indoor luxury dog kennel', 'Deluxe Kennel');
INSERT INTO HABITAT VALUES ('HAB02', 'Multi-level glass cattery with climbing trees', 'Glass Cattery');
INSERT INTO HABITAT VALUES ('HAB03', 'UV-heated glass terrarium for small mammals and reptiles', 'Glass Terrarium');
INSERT INTO HABITAT VALUES ('HAB04', 'Open ventilated playpen for puppies and rabbits', 'Indoor Playpen');

INSERT INTO CUSTOMER VALUES ('CUST001', 'Ahmad Zulkifli', '012-3456789', 'ahmad.zul@email.com', 'No. 14, Jalan Plumbum, Shah Alam');
INSERT INTO CUSTOMER VALUES ('CUST002', 'Tan Mei Ling', '016-7788990', 'meiling.tan@email.com', '22, Jalan SS15/4, Subang Jaya');
INSERT INTO CUSTOMER VALUES ('CUST003', 'Priya Nair', '019-2233445', 'priya.nair@email.com', '88, Jalan Maarof, Bangsar');
INSERT INTO CUSTOMER VALUES ('CUST004', 'Lim Wei Jie', '011-55667788', 'weijie.lim@email.com', '5, Jalan Setia Alam, Shah Alam');
INSERT INTO CUSTOMER VALUES ('CUST005', 'Nurul Aina', '013-9988776', 'nurul.aina@email.com', '19, Jalan Austin Perdana, Johor Bahru');

INSERT INTO SERVICE VALUES ('SRV01', 'Full Grooming Package', 'Bath, blow-dry, nail trim, ear cleaning, and coat styling', 95.00);
INSERT INTO SERVICE VALUES ('SRV02', 'Core Vaccination Booster', 'Annual DHPP / FVRCP booster administered by licensed vet', 120.00);
INSERT INTO SERVICE VALUES ('SRV03', 'Dental Scaling & Polish', 'Ultrasonic plaque removal and oral health check', 180.00);
INSERT INTO SERVICE VALUES ('SRV04', 'Microchipping & Registration', 'ISO-standard subcutaneous microchip implantation', 85.00);
INSERT INTO SERVICE VALUES ('SRV05', 'Overnight Pet Boarding', '24-hour supervised stay with 3 meals included', 65.00);

INSERT INTO EMPLOYEES VALUES ('950412105123', 'Sarah', 'Hisham', 'Female', 'Shah Alam, Selangor', '012-8811223', 'STR01');
INSERT INTO EMPLOYEES VALUES ('970823146234', 'Daniel', 'Chong', 'Male', 'Subang Jaya, Selangor', '017-4455667', 'STR02');
INSERT INTO EMPLOYEES VALUES ('941105085345', 'Kavitha', 'Rao', 'Female', 'Bangsar, Kuala Lumpur', '016-3322110', 'STR03');
INSERT INTO EMPLOYEES VALUES ('980219015456', 'Hafiz', 'Rahman', 'Male', 'Johor Bahru, Johor', '019-7766554', 'STR04');
INSERT INTO EMPLOYEES VALUES ('960630106567', 'Aisyah', 'Kamarudin', 'Female', 'Klang, Selangor', '014-6655443', 'STR01');

INSERT INTO PET VALUES ('PET001', 'Bella', 'Golden Retriever (Dog)', 3200.00, DATE '2026-06-15', 'Female', 12.50, 'Ipoh Breeder', 'Yes', 'STR01');
INSERT INTO PET VALUES ('PET002', 'Milo', 'British Shorthair (Cat)', 2800.00, DATE '2026-07-02', 'Male', 3.40, 'Penang Cattery', 'Yes', 'STR01');
INSERT INTO PET VALUES ('PET003', 'Charlie', 'Beagle (Dog)', 2400.00, DATE '2026-07-20', 'Male', 8.20, 'Melaka Kennel', 'Yes', 'STR02');
INSERT INTO PET VALUES ('PET004', 'Daisy', 'Persian (Cat)', 2600.00, DATE '2026-08-05', 'Female', 2.90, 'Kuala Lumpur', 'Yes', 'STR02');
INSERT INTO PET VALUES ('PET005', 'Max', 'Holland Lop (Rabbit)', 480.00, DATE '2026-09-10', 'Male', 1.45, 'Cameron Highlands', 'Yes', 'STR03');
INSERT INTO PET VALUES ('PET006', 'Luna', 'Siberian Husky (Dog)', 3600.00, DATE '2026-06-28', 'Female', 14.10, 'Ipoh Breeder', 'Yes', 'STR01');
INSERT INTO PET VALUES ('PET007', 'Oreo', 'Scottish Fold (Cat)', 2950.00, DATE '2026-08-18', 'Male', 3.10, 'Penang Cattery', 'Yes', 'STR03');
INSERT INTO PET VALUES ('PET008', 'Coco', 'Pomeranian (Dog)', 3100.00, DATE '2026-09-01', 'Female', 2.30, 'Johor Bahru', 'No', 'STR04');
INSERT INTO PET VALUES ('PET009', 'Simba', 'Maine Coon (Cat)', 3400.00, DATE '2026-07-12', 'Male', 5.20, 'Shah Alam', 'Yes', 'STR01');
INSERT INTO PET VALUES ('PET010', 'Snowy', 'Syrian Hamster', 95.00, DATE '2026-10-05', 'Female', 0.18, 'Subang Jaya', 'No', 'STR02');

INSERT INTO BRANCH_STORE_HABITAT VALUES ('HAB01', 'STR01', DATE '2025-01-10', 'Active');
INSERT INTO BRANCH_STORE_HABITAT VALUES ('HAB02', 'STR01', DATE '2025-01-10', 'Active');
INSERT INTO BRANCH_STORE_HABITAT VALUES ('HAB01', 'STR02', DATE '2025-03-15', 'Active');
INSERT INTO BRANCH_STORE_HABITAT VALUES ('HAB02', 'STR02', DATE '2025-03-15', 'Active');
INSERT INTO BRANCH_STORE_HABITAT VALUES ('HAB03', 'STR03', DATE '2025-05-20', 'Active');
INSERT INTO BRANCH_STORE_HABITAT VALUES ('HAB04', 'STR04', DATE '2025-06-01', 'Active');

INSERT INTO PETHABITAT VALUES ('HAB01', 'PET001', DATE '2026-10-01', DATE '2026-11-15'); -- Sold
INSERT INTO PETHABITAT VALUES ('HAB02', 'PET002', DATE '2026-10-05', DATE '2026-11-15'); -- Sold
INSERT INTO PETHABITAT VALUES ('HAB01', 'PET003', DATE '2026-10-12', DATE '2026-11-22'); -- Sold
INSERT INTO PETHABITAT VALUES ('HAB02', 'PET004', DATE '2026-10-20', NULL); -- Currently in stock
INSERT INTO PETHABITAT VALUES ('HAB03', 'PET005', DATE '2026-11-01', NULL); -- Currently in stock
INSERT INTO PETHABITAT VALUES ('HAB01', 'PET006', DATE '2026-11-03', NULL); -- Currently in stock
INSERT INTO PETHABITAT VALUES ('HAB02', 'PET007', DATE '2026-11-10', NULL); -- Currently in stock
INSERT INTO PETHABITAT VALUES ('HAB04', 'PET008', DATE '2026-11-12', NULL); -- Currently in stock
INSERT INTO PETHABITAT VALUES ('HAB02', 'PET009', DATE '2026-11-18', NULL); -- Currently in stock
INSERT INTO PETHABITAT VALUES ('HAB03', 'PET010', DATE '2026-11-25', NULL); -- Currently in stock

INSERT INTO MEDICAL_RECORDS VALUES ('MED001', 'Mild Ear Mites', 'Otic Ear Drops', '7 Days', '2 drops twice daily', 'PET004');
INSERT INTO MEDICAL_RECORDS VALUES ('MED002', 'Post-Vaccination Observation', 'Antihistamine Tablet', '3 Days', '1/2 tablet daily', 'PET006');
INSERT INTO MEDICAL_RECORDS VALUES ('MED003', 'Minor Skin Allergy', 'Medicated Oatmeal Shampoo & Balm', '14 Days', 'Apply once daily', 'PET008');
INSERT INTO MEDICAL_RECORDS VALUES ('MED004', 'Routine Deworming', 'Oral Dewormer Syrup', '1 Day', '2.5 ml single dose', 'PET009');

INSERT INTO FEEDING_SCHEDULES VALUES ('FED001', '08:00 AM', 'Royal Canin Persian Kitten Dry Food', 'PET004');
INSERT INTO FEEDING_SCHEDULES VALUES ('FED002', '08:30 AM', 'Timothy Hay & Organic Pellets', 'PET005');
INSERT INTO FEEDING_SCHEDULES VALUES ('FED003', '09:00 AM', 'High-Protein Salmon Puppy Kibble', 'PET006');
INSERT INTO FEEDING_SCHEDULES VALUES ('FED004', '12:30 PM', 'Steamed Chicken & Cat Wet Gravy', 'PET007');
INSERT INTO FEEDING_SCHEDULES VALUES ('FED005', '05:00 PM', 'Grain-Free Small Breed Puppy Kibble', 'PET008');
INSERT INTO FEEDING_SCHEDULES VALUES ('FED006', '06:00 PM', 'Maine Coon Adult Formula Kibble', 'PET009');

INSERT INTO SERVICE_BOOKING VALUES ('BKG001', DATE '2026-12-08', 'Pending', 'SRV01', 'CUST001', 'STR01');
INSERT INTO SERVICE_BOOKING VALUES ('BKG002', DATE '2026-12-08', 'Completed', 'SRV02', 'CUST002', 'STR02');
INSERT INTO SERVICE_BOOKING VALUES ('BKG003', DATE '2026-12-09', 'Pending', 'SRV03', 'CUST003', 'STR03');
INSERT INTO SERVICE_BOOKING VALUES ('BKG004', DATE '2026-12-10', 'Pending', 'SRV04', 'CUST004', 'STR01');
INSERT INTO SERVICE_BOOKING VALUES ('BKG005', DATE '2026-12-11', 'Cancelled', 'SRV05', 'CUST005', 'STR04');

INSERT INTO SALES VALUES ('SLS001', DATE '2026-11-15', 'Credit Card', 5800.00, 'CUST001', '950412105123', 'STR01');
INSERT INTO SALES VALUES ('SLS002', DATE '2026-11-22', 'E-Wallet', 2350.00, 'CUST002', '970823146234', 'STR02');

INSERT INTO SALES_DETAIL VALUES ('SLS001', 'PET001', 3100.00);
INSERT INTO SALES_DETAIL VALUES ('SLS001', 'PET002', 2700.00);
INSERT INTO SALES_DETAIL VALUES ('SLS002', 'PET003', 2350.00);

COMMIT;