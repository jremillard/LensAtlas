# Wide-angle lens, 5 elements, 2.73 mm, f/2.2

- lens: US11668898B2/embodiment-4
- source: US11668898B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.73
- f_number: 2.2
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Image lens assembly, image
capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length
is 2.73 mm at f/2.2, with a half field of 50 degrees.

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
- Half field: 50.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.042 | air | stop |
| 2 | 2.206 | 0.485 | 1.545 / 56.1 | element 1, asphere |
| 3 | -28.184 | 0.234 | air | asphere |
| 4 | -4.826 | 0.766 | 1.545 / 56.1 | element 2, asphere |
| 5 | -1.182 | -0.487 | air | asphere |
| 6 | infinity | 0.63 | air |  |
| 7 | -0.583 | 0.315 | 1.669 / 19.5 | element 3, asphere |
| 8 | -1.099 | 0.048 | air | asphere |
| 9 | 1.551 | 0.35 | 1.566 / 37.4 | element 4, asphere |
| 10 | 2.883 | 0.277 | air | asphere |
| 11 | 1.115 | 0.478 | 1.545 / 56.1 | element 5, asphere |
| 12 | 0.876 | 0.6 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.293 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.58335 | -6.2507E-02 | -6.695E-02 | 2.2745E-02 | -3.8237E-01 | 0 | 0 | 0 |
| 3 | 90 | -1.6773E-01 | -1.6238E-01 | -2.172E-01 | 5.1828E-02 | 0 | 0 | 0 |
| 4 | 7.5655 | -2.032E-01 | -2.3095E-01 | 8.9386E-02 | -9.09E-01 | 9.0873E-01 | 0 | 0 |
| 5 | -1.5803 | 7.9956E-02 | -1.474E+00 | 2.7905E+00 | -1.2379E-01 | -5.9394E+00 | 6.7769E+00 | -2.309E+00 |
| 7 | -0.95914 | 1.0191E+00 | -4.3415E+00 | 1.2321E+01 | -2.0536E+01 | 2.1565E+01 | -1.5917E+01 | 8.3483E+00 |
| 8 | -0.86279 | 2.3206E-01 | -1.0179E+00 | 2.9252E+00 | -4.962E+00 | 5.1765E+00 | -3.2719E+00 | 1.1539E+00 |
| 9 | -0.7167 | -2.4947E-01 | 6.3836E-01 | -1.1085E+00 | 1.1626E+00 | -8.6847E-01 | 4.6074E-01 | -1.6123E-01 |
| 10 | 0.48878 | -8.0232E-02 | 4.7892E-01 | -8.2306E-01 | 6.7364E-01 | -3.2594E-01 | 9.7613E-02 | -1.7701E-02 |
| 11 | -0.99298 | -5.1139E-01 | 2.9731E-01 | -1.8246E-01 | 9.8882E-02 | -3.5455E-02 | 7.8587E-03 | -1.0448E-03 |
| 12 | -1.5902 | -3.7764E-01 | 2.7463E-01 | -1.5351E-01 | 6.2519E-02 | -1.7523E-02 | 3.2457E-03 | -3.7789E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 7 | -2.202E+00 | 0 |
| 8 | -1.7195E-01 | 0 |
| 9 | 3.2431E-02 | -2.7777E-03 |
| 10 | 1.7767E-03 | -7.568E-05 |
| 11 | 7.6719E-05 | -2.3988E-06 |
| 12 | 2.4983E-05 | -7.1326E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.73 | mm | 0.0109 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.78 | mm | 0.0302 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.67 | mm | 0.0214 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -2.46 | mm | 0.0197 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.42 | mm | 0.0434 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -25.31 | mm | 0.202 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
