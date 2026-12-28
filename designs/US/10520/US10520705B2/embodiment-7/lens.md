# Miniature camera lens, 6 elements, 4.77 mm, f/1.85

- lens: US10520705B2/embodiment-7
- source: US10520705B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.77
- f_number: 1.85
- half_field_deg: 39.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Imaging lens system, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 4.77 mm at f/1.85, with a half field of 39.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.538 | air | stop |
| 2 | 1.649 | 0.834 | 1.545 / 56.1 | element 1, asphere |
| 3 | 5.802 | 0.1 | air | asphere |
| 4 | 10.265 | 0.253 | 1.671 / 19.3 | element 2, asphere |
| 5 | 3.927 | 0.237 | air | asphere |
| 6 | infinity | 0.091 | air |  |
| 7 | 7.599 | 0.288 | 1.584 / 28.2 | element 3, asphere |
| 8 | 6.39 | 0.265 | air | asphere |
| 9 | 5.241 | 0.3 | 1.614 / 26 | element 4, asphere |
| 10 | 6.253 | 0.468 | air | asphere |
| 11 | 18.771 | 0.605 | 1.544 / 56 | element 5, asphere |
| 12 | -1.725 | 0.247 | air | asphere |
| 13 | -3.712 | 0.391 | 1.534 / 55.9 | element 6, asphere |
| 14 | 1.853 | 0.5 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 0.528 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.097066 | 3.8359E-03 | -1.2537E-02 | 4.0049E-02 | -5.3986E-02 | 3.4168E-02 | -8.8509E-03 | 0 |
| 3 | 10.391 | -9.7672E-02 | 1.0412E-01 | -1.0418E-01 | 7.9624E-02 | -3.9262E-02 | 7.5055E-03 | 0 |
| 4 | 66.125 | -1.4379E-01 | 2.4896E-01 | -2.3462E-01 | 1.5482E-01 | -6.1858E-02 | 1.1119E-02 | 0 |
| 5 | 11.553 | -9.3406E-02 | 1.9258E-01 | -1.5981E-01 | 7.6428E-02 | -1.3304E-02 | 0 | 0 |
| 7 | -89.521 | -1.2873E-01 | 1.7612E-01 | -4.0418E-01 | 5.0072E-01 | -3.5262E-01 | 9.9896E-02 | 0 |
| 8 | 22.837 | -1.7185E-01 | 1.136E-01 | -2.0517E-02 | -2.7583E-01 | 4.2956E-01 | -2.8232E-01 | 7.0972E-02 |
| 9 | -0.13389 | -2.006E-01 | 1.3464E-01 | -9.4951E-02 | 3.7167E-02 | 2.4787E-03 | -1.1779E-02 | 3.6543E-03 |
| 10 | -8.2386 | -1.7146E-01 | 8.627E-02 | -5.8252E-02 | 3.8828E-02 | -1.342E-02 | 2.0603E-03 | -1.081E-04 |
| 11 | 44.69 | 5.5663E-03 | -6.3147E-02 | 3.916E-02 | -2.3742E-02 | 1.1079E-02 | -2.9451E-03 | 4.1914E-04 |
| 12 | -6.0212 | 3.1851E-02 | -6.6409E-02 | 5.072E-02 | -2.3269E-02 | 7.4605E-03 | -1.6514E-03 | 2.3139E-04 |
| 13 | -4.7218 | -1.7073E-01 | 8.8736E-02 | -1.6378E-02 | 1.4527E-04 | 4.703E-04 | -8.9233E-05 | 7.8928E-06 |
| 14 | -14.05 | -1.1956E-01 | 7.1795E-02 | -2.9487E-02 | 8.0423E-03 | -1.4814E-03 | 1.8004E-04 | -1.3591E-05 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 0 | 0 |
| 11 | -2.9195E-05 | 7.3271E-07 |
| 12 | -1.7968E-05 | 5.8016E-07 |
| 13 | -3.5374E-07 | 6.4483E-09 |
| 14 | 5.7114E-07 | -1.016E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.77 | mm | 0.0191 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.95 | mm | 0.0316 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.63 | mm | 0.077 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -75.36 | mm | 0.603 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 47.45 | mm | 0.38 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.94 | mm | 0.0235 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.26 | mm | 0.0181 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
