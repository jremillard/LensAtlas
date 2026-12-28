# Miniature camera lens, 5 elements, 3.09 mm, f/2.65

- lens: US9182572B2/embodiment-2
- source: US9182572B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.09
- f_number: 2.65
- half_field_deg: 42.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing device and mobile terminal". It has 5 elements and 10 aspheric surfaces.
The focal length is 3.09 mm at f/2.65, with a half field of 42.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.337 | 0.361 | 1.544 / 55.9 | element 1, asphere |
| 2 | 5.942 | 0.018 | air | asphere |
| 3 | infinity | 0.254 | air | stop |
| 4 | -1.69 | 0.23 | 1.633 / 23.4 | element 2, asphere |
| 5 | -6.129 | 0.059 | air | asphere |
| 6 | 2.139 | 0.329 | 1.53 / 55.8 | element 3, asphere |
| 7 | -18.857 | 0.492 | air | asphere |
| 8 | -0.658 | 0.261 | 1.633 / 23.4 | element 4, asphere |
| 9 | -0.991 | 0.03 | air | asphere |
| 10 | 0.957 | 0.75 | 1.53 / 55.8 | element 5, asphere |
| 11 | 1.105 | 0.6 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.429 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.98306 | 5.3811E-03 | 4.856E-01 | -2.8029E+00 | 7.1256E+00 | -8.9347E+00 | 1.7338E+00 | 0 |
| 2 | -17.653 | -2.0506E-02 | -1.2159E+00 | 8.283E+00 | -3.487E+01 | 6.4776E+01 | -4.5727E+01 | 0 |
| 4 | -3.0428 | 1.3772E-02 | -1.8917E+00 | 1.1116E+01 | -3.6134E+01 | 5.4474E+01 | -1.9627E+01 | -2.0375E+01 |
| 5 | -96.173 | 4.3758E-02 | -2.7058E+00 | 1.3369E+01 | -3.1937E+01 | 4.1297E+01 | -2.626E+01 | 6.0865E+00 |
| 6 | -3.5988 | 1.7612E-01 | -1.9289E+00 | 5.2541E+00 | -6.2452E+00 | 7.1635E-01 | 5.3957E+00 | -4.089E+00 |
| 7 | -99 | 2.8814E-01 | 1.3144E-01 | -3.6261E+00 | 9.5438E+00 | -1.1485E+01 | 6.897E+00 | -1.7526E+00 |
| 8 | -4.8046 | 1.3266E-01 | -4.9689E-02 | 9.2936E-01 | -4.5243E+00 | 6.3418E+00 | -3.3398E+00 | 5.0261E-01 |
| 9 | -4.3835 | -1.8054E-01 | 8.465E-01 | -9.8207E-01 | -3.0185E-01 | 1.2324E+00 | -7.6618E-01 | 1.5183E-01 |
| 10 | -8.7881 | -1.0311E-01 | 7.9984E-02 | -7.8799E-02 | 4.2369E-02 | -1.144E-02 | 1.5269E-03 | -8.101E-05 |
| 11 | -4.8356 | -9.6519E-02 | 5.8686E-02 | -3.2293E-02 | 1.1349E-02 | -2.4816E-03 | 3.0209E-04 | -1.5193E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.09 | mm | 0.0124 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.08 | mm | 0.0246 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.76 | mm | 0.0301 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.64 | mm | 0.0291 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.46 | mm | 0.0357 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.89 | mm | 0.0391 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
