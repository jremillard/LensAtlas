# Wide-angle lens, 6 elements, 1.67 mm, f/2.45

- lens: US9952412B2/embodiment-7
- source: US9952412B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.67
- f_number: 2.45
- half_field_deg: 65.8
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN Precision Co., Ltd. from the patent "Imaging lens system, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 1.67 mm at f/2.45, with a half field of 65.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 65.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.319 | 0.721 | 1.545 / 56.1 | element 1, asphere |
| 2 | 1.762 | 0.453 | air | asphere |
| 3 | 3.048 | 0.41 | 1.66 / 20.4 | element 2, asphere |
| 4 | 3.493 | 0.114 | air | asphere |
| 5 | infinity | 0.009 | air | stop |
| 6 | 6.955 | 0.569 | 1.544 / 56 | element 3, asphere |
| 7 | -1.528 | 0.065 | air | asphere |
| 8 | 2.321 | 0.63 | 1.544 / 56 | element 4, asphere |
| 9 | -1.405 | 0.04 | air | asphere |
| 10 | -4.093 | 0.35 | 1.639 / 23.5 | element 5, asphere |
| 11 | 2.139 | 0.736 | air | asphere |
| 12 | 1.541 | 0.436 | 1.639 / 23.5 | element 6, asphere |
| 13 | 1.318 | 0.4 | air | asphere |
| 14 | infinity | 0.145 | 1.517 / 64.2 |  |
| 15 | infinity | 0.213 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1.2747 | 1.5183E-01 | -7.6713E-02 | 2.931E-02 | -6.8975E-03 | 9.1452E-04 | -5.0591E-05 | 0 |
| 2 | -56.686 | 1.0988E+00 | -3.1546E+00 | 9.3066E+00 | -1.781E+01 | 1.9282E+01 | -8.6743E+00 | 0 |
| 3 | -30.248 | -5.7658E-02 | -2.5882E-01 | 2.5328E-01 | -1.0432E+00 | 9.3518E-01 | 0 | 0 |
| 4 | -44.74 | 2.0652E-01 | -8.1909E-01 | 8.8727E+00 | -3.6092E+01 | 5.9982E+01 | 0 | 0 |
| 6 | -43.238 | 2.794E-03 | 2.5571E-01 | 2.1706E-01 | -9.8652E+00 | 4.1625E+01 | -5.4744E+01 | 0 |
| 7 | 2.2193 | -8.6366E-01 | 3.1182E+00 | -7.9401E+00 | 1.2849E+01 | -1.2081E+01 | 4.6325E+00 | 0 |
| 8 | -82.123 | -2.4013E-01 | 5.8978E-01 | -6.1712E-01 | 3.7789E-01 | -1.5523E+00 | 2.9434E+00 | -1.6792E+00 |
| 9 | -2.6774 | 1.7757E-01 | -8.0129E-01 | 9.4334E-01 | -8.5814E-01 | 6.2939E-02 | 5.6224E-01 | -1.3554E-01 |
| 10 | 10.566 | -1.2579E-01 | 1.6152E+00 | -8.4132E+00 | 2.0959E+01 | -3.1634E+01 | 2.5406E+01 | -8.0307E+00 |
| 11 | -43.326 | 1.0363E-01 | 1.3688E-01 | -6.1946E-01 | 7.5505E-01 | -4.5434E-01 | 1.3946E-01 | -1.75E-02 |
| 12 | -10.582 | -5.2009E-02 | -2.4741E-01 | 2.2531E-01 | -8.1391E-02 | 1.3562E-02 | -7.8947E-04 | -1.6238E-05 |
| 13 | -4.6002 | -8.7143E-02 | -5.6008E-02 | 8.0135E-02 | -4.3424E-02 | 1.2055E-02 | -1.6873E-03 | 9.4402E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.67 | mm | 0.00668 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -2.2 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 26.53 | mm | 0.212 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.36 | mm | 0.0189 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.71 | mm | 0.0137 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.15 | mm | 0.0172 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -60.52 | mm | 0.484 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element6` (calculated -59.9531): weak meniscus element (radii 3 decimals),
  so the printed -60.52 cannot be reproduced more closely than about 2%.
