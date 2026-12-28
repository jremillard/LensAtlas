# Miniature camera lens, 6 elements, 3.27 mm, f/2.1

- lens: US9201216B2/embodiment-3
- source: US9201216B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.27
- f_number: 2.1
- half_field_deg: 42
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens
assembly, image capturing device and mobile terminal". It has 6 elements and 12 aspheric surfaces.
The focal length is 3.27 mm at f/2.1, with a half field of 42 degrees.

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
- Half field: 42.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.152 | 0.209 | 1.572 / 56 | element 1, asphere |
| 2 | 1.856 | 0.281 | air | asphere |
| 3 | infinity | -0.16 | air | stop |
| 4 | 1.452 | 0.409 | 1.572 / 56 | element 2, asphere |
| 5 | 9.347 | 0.05 | air | asphere |
| 6 | 3.497 | 0.24 | 1.639 / 23.5 | element 3, asphere |
| 7 | 2.023 | 0.268 | air | asphere |
| 8 | 14.953 | 0.343 | 1.572 / 56 | element 4, asphere |
| 9 | -18.904 | 0.346 | air | asphere |
| 10 | -19.928 | 0.331 | 1.639 / 23.5 | element 5, asphere |
| 11 | 28.794 | 0.289 | air | asphere |
| 12 | 1.298 | 0.753 | 1.572 / 56 | element 6, asphere |
| 13 | 1.235 | 0.5 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.304 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -7.7292 | -8.1254E-02 | 2.7219E-02 | -8.4889E-02 | 9.6244E-02 | -4.9565E-02 | 1.1378E-02 | 0 |
| 2 | -9.9551 | -1.6583E-01 | -1.0793E-02 | 7.8378E-02 | -1.3394E-02 | -3.6561E-02 | 2.047E-02 | 0 |
| 4 | -5.0357 | 6.4047E-02 | -5.6911E-02 | -2.6696E-02 | 1.1972E-01 | -9.3354E-02 | 2.4259E-02 | 0 |
| 5 | -13.728 | -5.3279E-02 | 9.7348E-02 | -3.0086E-01 | -2.7441E-02 | 6.2678E-01 | -3.5996E-01 | 0 |
| 6 | -14.498 | -1.3309E-01 | 2.1723E-01 | -3.2578E-01 | -8.7E-02 | 7.2863E-01 | -4.1022E-01 | 0 |
| 7 | -2.9779 | -6.7139E-02 | 2.3577E-01 | -4.5202E-01 | 6.1902E-01 | -5.1298E-01 | 1.9546E-01 | 0 |
| 8 | 2.8389 | -6.9742E-02 | 4.8713E-03 | 8.5464E-02 | -1.3054E-01 | 7.9621E-02 | 9.1185E-02 | -9.7056E-02 |
| 9 | -20 | -5.1967E-02 | -1.6778E-01 | 3.294E-01 | -4.2136E-01 | 2.9004E-01 | -5.3573E-02 | 0 |
| 10 | 5 | 1.6131E-02 | -2.0282E-01 | 5.8772E-01 | -1.4957E+00 | 1.9048E+00 | -1.2511E+00 | 3.2724E-01 |
| 11 | -20 | -2.8769E-01 | 6.1536E-01 | -8.9972E-01 | 7.7875E-01 | -4.1674E-01 | 1.2505E-01 | -1.565E-02 |
| 12 | -7.5428 | -1.3168E-01 | 4.7565E-02 | -9.8489E-03 | 6.7892E-04 | 1.8011E-04 | -3.9509E-05 | 2.2158E-06 |
| 13 | -4.4514 | -7.1558E-02 | 2.2757E-02 | -5.3898E-03 | 7.6087E-04 | -7.3262E-05 | 3.6035E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.27 | mm | 0.0131 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -31.82 | mm | 0.255 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.95 | mm | 0.0236 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -8.02 | mm | 0.0642 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 14.65 | mm | 0.117 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -18.38 | mm | 0.147 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 13.29 | mm | 0.106 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
