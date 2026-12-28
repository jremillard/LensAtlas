# Miniature camera lens, 6 elements, 6.48 mm, f/2.48

- lens: US11372204B2/embodiment-9
- source: US11372204B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.48
- f_number: 2.48
- half_field_deg: 22.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 6.48 mm at f/2.48, with a half field of 22.2 degrees.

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
- Half field: 22.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.672 | air | stop |
| 2 | 1.537 | 1.008 | 1.545 / 56.1 | element 1, asphere |
| 3 | -29.304 | 0.041 | air | asphere |
| 4 | -4.916 | 0.22 | 1.671 / 19.5 | element 2, asphere |
| 5 | -97.912 | 0.227 | air | asphere |
| 6 | infinity | 0.136 | air |  |
| 7 | -102.432 | 0.273 | 1.614 / 26 | element 3, asphere |
| 8 | 5.665 | 0.442 | air | asphere |
| 9 | 38.733 | 0.247 | 1.671 / 19.5 | element 4, asphere |
| 10 | -42.982 | 0.037 | air | asphere |
| 11 | -4.73 | 0.22 | 1.544 / 56 | element 5, asphere |
| 12 | -19.705 | 0.065 | air | asphere |
| 13 | infinity | 1.298 | air |  |
| 14 | -3.202 | 0.692 | 1.534 / 55.9 | element 6, asphere |
| 15 | -22.511 | 0.3 | air | asphere |
| 16 | infinity | 0.21 | 1.517 / 64.2 |  |
| 17 | infinity | 0.267 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.29164 | 4.0516E-03 | 6.1634E-03 | -2.8128E-03 | 1.2961E-03 | -7.9198E-04 | 0 | 0 |
| 3 | 83.692 | 5.3215E-02 | -1.8975E-02 | -1.4952E-02 | 1.4855E-02 | -4.1133E-03 | 0 | 0 |
| 4 | -77.102 | 1.1665E-01 | -3.3815E-02 | 2.1519E-02 | 6.6184E-03 | -9.5243E-03 | 0 | 0 |
| 5 | -90 | 2.0745E-01 | -2.1932E-01 | 7.0891E-01 | -1.1678E+00 | 1.1659E+00 | -4.5765E-01 | 0 |
| 7 | -90 | 1.0296E-02 | 1.2025E-02 | 2.7302E-01 | -3.7486E-01 | 2.9231E-01 | -8.7248E-02 | 0 |
| 8 | 24.664 | -8.1816E-02 | 5.5107E-02 | 7.3365E-02 | -1.1265E-01 | 3.8808E-02 | 1.1824E-02 | 0 |
| 9 | 90 | -3.0347E-01 | 6.9209E-01 | -4.4729E+00 | 1.3362E+01 | -2.1487E+01 | 1.7068E+01 | -5.1829E+00 |
| 10 | 53.222 | -6.2887E-01 | 1.7611E+00 | -4.2732E+00 | 6.8632E+00 | -7.8195E+00 | 5.2906E+00 | -1.4442E+00 |
| 11 | -3.9508 | -5.3393E-01 | 2.0617E+00 | -3.1536E+00 | 8.9897E-01 | 2.0998E+00 | -1.9803E+00 | 5.1497E-01 |
| 12 | -64.547 | 2.9783E-03 | 4.9427E-01 | -1.1798E+00 | 1.2897E+00 | -7.7264E-01 | 2.4623E-01 | -3.2922E-02 |
| 14 | -13.446 | -1.0046E-01 | 8.0823E-02 | -2.8968E-02 | 1.8585E-03 | 2.4678E-03 | -9.3112E-04 | 1.378E-04 |
| 15 | -90 | -1.2211E-01 | 7.6876E-02 | -3.5692E-02 | 1.209E-02 | -3.0336E-03 | 5.1117E-04 | -4.8898E-05 |

| surface | A18 |
|---|---|
| 2 | 0 |
| 3 | 0 |
| 4 | 0 |
| 5 | 0 |
| 7 | 0 |
| 8 | 0 |
| 9 | 0 |
| 10 | 0 |
| 11 | 0 |
| 12 | 0 |
| 14 | -7.6699E-06 |
| 15 | 1.9552E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.48 | mm | 0.0259 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.71 | mm | 0.0217 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.72 | mm | 0.0618 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -8.74 | mm | 0.0699 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 30.41 | mm | 0.243 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -11.5 | mm | 0.092 | printed | TABLE-US-00024 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -7.08 | mm | 0.0566 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
