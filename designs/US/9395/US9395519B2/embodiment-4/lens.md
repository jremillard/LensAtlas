# Miniature camera lens, 6 elements, 4.94 mm, f/2.05

- lens: US9395519B2/embodiment-4
- source: US9395519B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.94
- f_number: 2.05
- half_field_deg: 36.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging lens system, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 4.94 mm at f/2.05, with a half field of 36.9 degrees.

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
- Half field: 36.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.357 | air | stop |
| 2 | 1.977 | 0.456 | 1.544 / 55.9 | element 1, asphere |
| 3 | 3.178 | 0.161 | air | asphere |
| 4 | 3.306 | 0.51 | 1.544 / 55.9 | element 2, asphere |
| 5 | -10.308 | 0.052 | air | asphere |
| 6 | -22.625 | 0.313 | 1.639 / 23.5 | element 3, asphere |
| 7 | 3.626 | 0.375 | air | asphere |
| 8 | 9.179 | 0.648 | 1.639 / 23.5 | element 4, asphere |
| 9 | 10.296 | 0.541 | air | asphere |
| 10 | 7.234 | 1.054 | 1.544 / 55.9 | element 5, asphere |
| 11 | -1.301 | 0.091 | air | asphere |
| 12 | -4.435 | 0.44 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.167 | 0.6 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.511 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.15659 | -1.5339E-02 | -2.0336E-03 | -3.8295E-03 | 0 | 0 | 0 | 0 |
| 3 | -1.0804 | -7.4793E-02 | -6.9664E-03 | 1.528E-02 | 0 | 0 | 0 | 0 |
| 4 | -34.756 | 4.1811E-03 | -1.63E-01 | 1.6631E-01 | -5.9939E-02 | 6.193E-03 | 0 | 0 |
| 5 | -10.122 | -1.087E-01 | 1.2085E-01 | -9.7651E-02 | 3.8683E-02 | -7.3032E-03 | 0 | 0 |
| 6 | -88.508 | -4.8686E-02 | 1.9409E-01 | -2.4427E-01 | 1.2681E-01 | -2.613E-02 | 1.5635E-03 | 0 |
| 7 | 5.4357 | -2.3833E-02 | 9.8953E-02 | -1.5385E-01 | 1.0265E-01 | -3.2866E-02 | 4.9648E-03 | 0 |
| 8 | -1.989 | -7.4565E-02 | 4.2138E-02 | -1.3436E-02 | 1.3858E-03 | 0 | 0 | 0 |
| 9 | -39.939 | -6.9569E-02 | 2.4262E-02 | -8.0066E-03 | 4.0015E-03 | -7.4029E-04 | 0 | 0 |
| 10 | 5.2418 | -8.9502E-03 | -2.2068E-03 | -7.0854E-03 | 2.2934E-03 | -1.8598E-04 | 0 | 0 |
| 11 | -8.3571 | 7.3297E-02 | -2.8902E-02 | 3.6114E-03 | 1.1395E-03 | -4.7956E-04 | 6.1037E-05 | -2.6308E-06 |
| 12 | 1.1967 | 4.2408E-02 | -5.9246E-02 | 3.4638E-02 | -9.3026E-03 | 1.2885E-03 | -9.0034E-05 | 2.5327E-06 |
| 13 | -8.525 | -4.1372E-02 | 9.068E-03 | -1.1766E-03 | 5.333E-05 | 3.5611E-06 | -4.7937E-07 | 1.4972E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.94 | mm | 0.0198 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 8.48 | mm | 0.0678 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.66 | mm | 0.0373 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.87 | mm | 0.039 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 107.95 | mm | 0.864 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.12 | mm | 0.017 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.65 | mm | 0.0132 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
