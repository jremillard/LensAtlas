# Miniature camera lens, 6 elements, 4.17 mm, f/2.53

- lens: US9557530B2/embodiment-7
- source: US9557530B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.17
- f_number: 2.53
- half_field_deg: 41.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and mobile device". It has 6 elements and 12 aspheric surfaces. The
focal length is 4.17 mm at f/2.53, with a half field of 41.5 degrees.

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
- Half field: 41.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.011 | air | stop |
| 2 | 3.908 | 0.327 | 1.544 / 55.9 | element 1, asphere |
| 3 | 3.859 | 0.094 | air | asphere |
| 4 | 1.86 | 0.277 | 1.544 / 55.9 | element 2, asphere |
| 5 | 2.774 | 0.145 | air | asphere |
| 6 | 1.654 | 0.237 | 1.544 / 55.9 | element 3, asphere |
| 7 | 1.542 | 0.219 | air | asphere |
| 8 | infinity | 1.081 | 1.544 / 55.9 | element 4, asphere |
| 9 | -2.736 | 0.05 | air | asphere |
| 10 | -8.132 | 0.636 | 1.639 / 23.5 | element 5, asphere |
| 11 | 5.743 | 0.582 | air | asphere |
| 12 | 1.415 | 1.3 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.493 | 0.8 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.296 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.73768 | -2.0453E-02 | 3.5946E-03 | -3.0831E-02 | 3.4859E-02 | -4.0383E-02 | 2.0851E-02 | 0 |
| 3 | -16.243 | -8.4434E-02 | -2.8192E-02 | 8.9352E-03 | 2.5943E-02 | -6.2313E-02 | 3.733E-02 | 0 |
| 4 | -2.5833 | -1.0061E-03 | -2.7441E-02 | -4.4951E-02 | -8.8136E-03 | 1.3863E-02 | -3.3705E-03 | 0 |
| 5 | 3.3898 | -4.9914E-02 | 8.8642E-02 | -1.7474E-01 | 3.6395E-02 | 4.6956E-02 | -2.3653E-02 | 0 |
| 6 | -0.28205 | -2.6015E-01 | 6.5911E-02 | -1.0055E-01 | 1.2036E-01 | -4.6881E-02 | 3.7284E-03 | 0 |
| 7 | -6.0331 | 3.6866E-02 | -1.9942E-01 | 2.0758E-01 | -1.2447E-01 | 4.1671E-02 | -7.2131E-03 | 0 |
| 8 | 0 | 4.056E-02 | -2.5947E-02 | 4.1616E-02 | -6.3876E-02 | 4.1023E-02 | -1.3193E-02 | 1.5952E-03 |
| 9 | 0.65174 | -2.9287E-01 | 4.1164E-01 | -4.5433E-01 | 3.28E-01 | -1.3618E-01 | 2.8578E-02 | -2.1009E-03 |
| 10 | -1 | -4.1904E-01 | 5.5905E-01 | -5.9506E-01 | 4.2916E-01 | -1.8005E-01 | 3.9053E-02 | -3.3323E-03 |
| 11 | -44.78 | -2.7979E-01 | 2.8999E-01 | -2.0777E-01 | 9.9426E-02 | -2.8408E-02 | 4.3736E-03 | -2.799E-04 |
| 12 | -0.76561 | -2.1734E-01 | 8.5505E-02 | -3.0278E-02 | 7.4662E-03 | -1.1326E-03 | 9.3716E-05 | -3.2631E-06 |
| 13 | -1.1821 | -1.0157E-01 | 2.9242E-02 | -5.9688E-03 | 7.8787E-04 | -6.3466E-05 | 2.8078E-06 | -5.2149E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.17 | mm | 0.0167 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 419.76 | mm | 3.36 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 9.38 | mm | 0.075 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -168.78 | mm | 1.35 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.03 | mm | 0.0402 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.17 | mm | 0.0414 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 7.44 | mm | 0.0595 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element3` (calculated -164.519): very weak element (|f|/f about 40; printed
  -168.78, calc -164.52); explained by rounding of the printed radii/index.
