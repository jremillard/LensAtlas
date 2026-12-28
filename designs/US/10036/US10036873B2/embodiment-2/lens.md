# Wide-angle lens, 6 elements, 2.62 mm, f/1.96

- lens: US10036873B2/embodiment-2
- source: US10036873B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.62
- f_number: 1.96
- half_field_deg: 46.6
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens, image
capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 2.62 mm at f/1.96, with a half field of 46.6 degrees.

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
- Half field: 46.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.273 | 0.304 | 1.544 / 55.9 | element 1, asphere |
| 2 | -2.796 | 0.075 | air | asphere |
| 3 | 0.992 | 0.301 | 1.515 / 56.5 | element 2, asphere |
| 4 | 0.871 | 0.234 | air | asphere |
| 5 | infinity | 0.102 | air | stop |
| 6 | 7.727 | 0.666 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.23 | 0.03 | air | asphere |
| 8 | 12.375 | 0.27 | 1.66 / 20.4 | element 4, asphere |
| 9 | 2.324 | 0.492 | air | asphere |
| 10 | -1.084 | 0.602 | 1.544 / 55.9 | element 5, asphere |
| 11 | -0.728 | 0.04 | air | asphere |
| 12 | 1.652 | 0.442 | 1.639 / 23.5 | element 6, asphere |
| 13 | 0.864 | 0.6 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.383 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -71.311 | 1.1743E-01 | -7.2426E-02 | 3.8003E-02 | -7.9509E-03 | 0 | 0 | 0 |
| 2 | -69.848 | 1.0572E-01 | -7.5048E-02 | 6.1201E-02 | -1.8856E-02 | 0 | 0 | 0 |
| 3 | -0.7157 | -5.0713E-02 | -3.4419E-01 | 5.4864E-01 | -4.001E-01 | 0 | 0 | 0 |
| 4 | -3.3207 | 2.35E-01 | -2.1137E-01 | 1.3803E-01 | 0 | 0 | 0 | 0 |
| 6 | -1 | -3.3636E-02 | -1.5431E-01 | 2.7783E-01 | -8.0092E-01 | 0 | 0 | 0 |
| 7 | -1.7348 | -1.0548E-01 | 1.6806E-01 | -1.122E+00 | 1.8553E+00 | -1.3752E+00 | 0 | 0 |
| 8 | 48.422 | -2.9688E-01 | 6.561E-01 | -1.7488E+00 | 2.6414E+00 | -2.0839E+00 | 7.0793E-01 | 0 |
| 9 | -19.643 | -1.3814E-01 | 2.8313E-01 | -5.0703E-01 | 5.4571E-01 | -3.0528E-01 | 7.4431E-02 | 0 |
| 10 | -0.89745 | 1.208E-01 | -3.7127E-01 | 9.5745E-01 | -5.7183E-01 | -2.1161E-01 | 3.2578E-01 | -8.9311E-02 |
| 11 | -4.7053 | -6.9395E-01 | 1.4355E+00 | -2.345E+00 | 2.656E+00 | -1.6842E+00 | 5.4246E-01 | -6.9854E-02 |
| 12 | -0.61276 | -2.6857E-01 | 1.6007E-01 | -6.9018E-02 | 1.8902E-02 | -3.1184E-03 | 2.813E-04 | -1.0725E-05 |
| 13 | -5.5667 | -9.7006E-02 | 4.5669E-02 | -1.3189E-02 | 1.9318E-03 | -7.3584E-05 | -1.1654E-05 | 9.9606E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.62 | mm | 0.0105 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 28.8 | mm | 0.23 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -87.97 | mm | 0.704 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.38 | mm | 0.035 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.55 | mm | 0.0204 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.63 | mm | 0.029 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element2` (calculated -89.815): weak meniscus; rounding of the printed data
  alone spans -96 to -84 around -87.97.
