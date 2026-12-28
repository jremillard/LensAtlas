# Miniature camera lens, 7 elements, 2.99 mm, f/2.48

- lens: US9753257B2/example-5
- source: US9753257B2
- example: Example 5, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.99
- f_number: 2.48
- half_field_deg: 38.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 7 elements and 14 aspheric surfaces. The focal length is
2.99 mm at f/2.48, with a half field of 38.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -8.66136 | 0.255 | 1.54488 / 54.87 | element 1, asphere |
| 2 | 5.27973 | 0.466 | air | asphere |
| 3 | 1.42663 | 0.519 | 1.54367 / 56.05 | element 2, asphere |
| 4 | 6.1299 | 0.2 | air | asphere |
| 5 | 2.85892 | 0.258 | 1.6335 / 23.62 | element 3, asphere |
| 6 | 1.70795 | 0.256 | air | asphere |
| 7 | infinity | 0.03 | air | stop |
| 8 | 5.67657 | 0.644 | 1.54488 / 54.87 | element 4, asphere |
| 9 | -1.67067 | 0.289 | air | asphere |
| 10 | -2.10572 | 0.252 | 1.6335 / 23.62 | element 5, asphere |
| 11 | -10.76902 | 0.141 | air | asphere |
| 12 | 3.52673 | 0.641 | 1.54367 / 56.05 | element 6, asphere |
| 13 | -1.11112 | 0.277 | air | asphere |
| 14 | -0.97225 | 0.258 | 1.54488 / 54.87 | element 7, asphere |
| 15 | 3.99984 | 0.3 | air | asphere |
| 16 | infinity | 0.25 | 1.51633 / 64.14 |  |
| 17 | infinity | 0.485 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 1 | -4.7309634 | 6.6519826E-02 | -3.8240701E-02 | 9.5160172E-03 | -6.2792793E-03 | 5.0632948E-03 | -7.2407743E-04 | -9.5672882E-04 |
| 2 | 3.823482 | -4.0464301E-02 | -2.4690945E-02 | 3.8484723E-02 | -1.4478283E-02 | 1.3498719E-02 | -2.3879596E-02 | 1.9990238E-02 |
| 3 | -5.4015081 | 1.271851E-01 | -1.1278434E-01 | 3.3805097E-01 | -1.5166796E+00 | 2.793426E+00 | -2.5176472E+00 | 1.0094472E+00 |
| 4 | 3.4712603 | 1.0370201E-01 | -1.4690939E-02 | -2.4026956E-01 | 4.178617E-01 | -1.8630059E-01 | -2.1423972E-01 | 3.6080194E-03 |
| 5 | 4.8458207 | 1.2779772E-02 | -3.0925249E-03 | 1.0349385E+00 | -9.1530455E+00 | 2.9655163E+01 | -4.8733979E+01 | 3.6287815E+01 |
| 6 | 4.278418 | -1.8941575E-01 | 3.2344767E-01 | -5.1452141E-01 | 2.0972968E-01 | -2.8694887E+00 | -1.5276159E+00 | 3.6460385E+01 |
| 8 | -17.383112 | -3.8864643E-02 | -1.1454962E-02 | 5.2623956E-01 | -3.5181562E+00 | 7.9883942E+00 | -6.3976245E+00 | 2.1184177E+00 |
| 9 | 1.8966861 | -3.7960719E-02 | -2.4118651E-01 | 1.0121578E-01 | 1.5844513E-01 | 9.6480348E-01 | -3.4761193E-01 | -6.6231938E+00 |
| 10 | -0.24890172 | -2.1393809E-01 | 1.1683556E-01 | 8.4459327E-01 | -2.6094439E+00 | 1.2071064E+00 | 3.8700465E+00 | 2.2850673E-01 |
| 11 | -2.8532279 | -3.645273E-01 | 2.7423939E-01 | 5.7085485E-01 | -6.3041782E-01 | -1.1584021E+00 | 1.5381108E+00 | 8.4496038E-01 |
| 12 | -2.7035388 | -3.7814779E-01 | 3.9469685E-01 | 1.9286035E-01 | -5.6494917E-01 | -3.2832784E-03 | 5.2699693E-01 | -3.4881366E-01 |
| 13 | -4.1498362 | -2.9082452E-02 | 2.2367614E-02 | 1.3936095E-01 | -9.9803288E-02 | 4.1467203E-02 | 1.0131962E-01 | -4.0242806E-01 |
| 14 | -4.2414251 | -9.3438648E-02 | -1.0597781E-03 | 5.9907234E-02 | 2.5998279E-01 | -6.6748548E-01 | 5.7270495E-01 | -1.4370068E-01 |
| 15 | -20.999994 | -1.0426667E-01 | 6.9623442E-02 | -6.255686E-02 | 4.3045798E-02 | 3.4750978E-03 | -1.0941425E-02 | -6.206086E-04 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|
| 1 | 1.5390328E-04 | 1.5581833E-04 | 9.0785836E-06 | -1.3013123E-05 | -1.0660855E-05 | 3.3887589E-06 |
| 2 | -1.0157752E-02 | 4.1712994E-03 | -1.3490128E-03 | 2.533832E-04 | -2.1763693E-05 | 1.3527174E-06 |
| 3 | -5.9291291E-03 | -2.6240533E-02 | -2.428707E-01 | 3.3943589E-01 | -1.9812289E-01 | 4.3104654E-02 |
| 4 | 1.0302844E-01 | 3.1483402E-01 | -2.2066717E-01 | -1.0260211E-01 | 5.6660687E-02 | 1.1093197E-02 |
| 5 | 1.4873225E+00 | -1.7831974E+01 | -5.7853026E-01 | 2.112959E+01 | -1.95899E+01 | 6.2037483E+00 |
| 6 | -4.836804E+01 | -6.4316234E+01 | 1.9558909E+02 | -1.8698211E+02 | 1.3789323E+02 | -7.6092545E+01 |
| 8 | -1.1713514E+01 | 2.0808301E+01 | -3.0790821E+01 | 7.9090623E+01 | -9.8519036E+01 | 4.0149165E+01 |
| 9 | 4.2432956E+00 | 9.7475168E+00 | -1.9614892E+00 | -1.0499385E+01 | -2.9932091E+00 | 7.6176103E+00 |
| 10 | -1.3943731E+01 | 8.1082756E+00 | 1.561724E+01 | -1.5836941E+01 | -1.2160394E+00 | 3.7073307E+00 |
| 11 | -8.7182946E-01 | -1.3096954E+00 | 1.205395E+00 | -8.7378129E-02 | -2.32253E-02 | -4.7332007E-02 |
| 12 | 3.7765132E-02 | -5.2336893E-03 | -2.3045914E-02 | 1.2277841E-01 | -1.0374594E-01 | 2.6040699E-02 |
| 13 | 4.4092713E-01 | -2.3441237E-01 | 6.4580231E-02 | 7.8255576E-03 | -1.6953869E-02 | 4.8863846E-03 |
| 14 | 1.6745312E-02 | -2.6837232E-02 | -4.5289313E-02 | 4.115701E-02 | 1.0337148E-04 | -3.8112884E-03 |
| 15 | -7.6177685E-03 | 9.6333556E-03 | -1.8406909E-04 | -3.0699318E-03 | 1.1338789E-03 | -1.0246265E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.99 | mm | 0.012 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.95 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
