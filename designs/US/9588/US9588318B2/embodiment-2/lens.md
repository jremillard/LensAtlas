# Miniature camera lens, 6 elements, 4.76 mm, f/2.42

- lens: US9588318B2/embodiment-2
- source: US9588318B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.76
- f_number: 2.42
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical
system, image capturing device and portable device". It has 6 elements and 12 aspheric surfaces. The
focal length is 4.76 mm at f/2.42, with a half field of 39 degrees.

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
- Half field: 39.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.322 | air | stop |
| 2 | 1.673 | 0.53 | 1.544 / 55.9 | element 1, asphere |
| 3 | 17.663 | 0.043 | air | asphere |
| 4 | 6.139 | 0.198 | 1.639 / 23.5 | element 2, asphere |
| 5 | 2.575 | 0.341 | air | asphere |
| 6 | 120.746 | 0.636 | 1.544 / 55.9 | element 3, asphere |
| 7 | -20.094 | 0.41 | air | asphere |
| 8 | infinity | 0.508 | 1.639 / 23.5 | element 4, asphere |
| 9 | 44.027 | 0.198 | air | asphere |
| 10 | 3.912 | 0.32 | 1.544 / 55.9 | element 5, asphere |
| 11 | 4.445 | 0.441 | air | asphere |
| 12 | 3.155 | 0.849 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.725 | 0.5 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.335 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.4997 | -1.7841E-02 | 8.2716E-02 | -3.729E-01 | 8.6497E-01 | -1.1321E+00 | 7.7682E-01 | -2.2099E-01 |
| 3 | -41.136 | -1.0373E-01 | 2.762E-01 | -2.5453E-01 | -1.1512E-01 | 4.7571E-01 | -3.9748E-01 | 1.0377E-01 |
| 4 | -8.4623 | -1.7629E-01 | 4.1988E-01 | -3.2418E-01 | -3.3651E-01 | 1.0234E+00 | -8.8408E-01 | 2.6366E-01 |
| 5 | -16.832 | 3.3327E-02 | 6.686E-02 | 7.9112E-02 | -4.0125E-01 | 6.5046E-01 | -4.4405E-01 | 1.1374E-01 |
| 6 | -30.967 | -5.3358E-02 | 4.6274E-02 | -1.8924E-01 | 4.6722E-01 | -6.3843E-01 | 4.659E-01 | -1.2913E-01 |
| 7 | 5 | -4.676E-02 | 2.65E-02 | -5.4834E-02 | 4.073E-02 | 3.7354E-04 | -1.5313E-02 | 6.8055E-03 |
| 8 | 0 | -5.1927E-02 | 5.7907E-02 | -1.124E-01 | 1.1977E-01 | -8.7292E-02 | 3.6112E-02 | -6.6351E-03 |
| 9 | -9.9999 | -6.9381E-05 | -7.1957E-02 | 8.4056E-02 | -5.6594E-02 | 2.217E-02 | -4.6778E-03 | 4.0809E-04 |
| 10 | -28.927 | 1.6612E-01 | -2.1383E-01 | 1.2611E-01 | -4.8334E-02 | 1.0573E-02 | -1.1223E-03 | 4.2552E-05 |
| 11 | -86.029 | 1.5015E-01 | -1.5579E-01 | 7.6436E-02 | -2.4365E-02 | 4.7816E-03 | -5.0537E-04 | 2.1796E-05 |
| 12 | -1.4835 | -1.7369E-01 | 5.6578E-02 | -1.1491E-02 | 1.8657E-03 | -2.2705E-04 | 1.666E-05 | -5.2659E-07 |
| 13 | -4.6685 | -8.5113E-02 | 3.0048E-02 | -8.0922E-03 | 1.4444E-03 | -1.5946E-04 | 9.7918E-06 | -2.5276E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.76 | mm | 0.019 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.36 | mm | 0.0269 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.09 | mm | 0.0567 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 31.71 | mm | 0.254 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -68.9 | mm | 0.551 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 49.51 | mm | 0.396 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -8.98 | mm | 0.0718 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
