# Miniature camera lens, 5 elements, 8.56 mm, f/2.9

- lens: US10379322B2/embodiment-1
- source: US10379322B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.56
- f_number: 2.9
- half_field_deg: 19.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging system,
imaging apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 8.56 mm at f/2.9, with a half field of 19.1 degrees.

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
- Half field: 19.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.698 | 0.625 | 1.511 / 56.8 | element 1, asphere |
| 2 | 16.378 | 0.123 | air | asphere |
| 3 | infinity | 0.223 | air | stop |
| 4 | -3.936 | 0.267 | 1.582 / 30.2 | element 2, asphere |
| 5 | 2.843 | 0.305 | air | asphere |
| 6 | infinity | 0.109 | air |  |
| 7 | 2.471 | 0.998 | 1.582 / 30.2 | element 3, asphere |
| 8 | 25.512 | 0.04 | air | asphere |
| 9 | 6.043 | 0.669 | 1.544 / 56 | element 4, asphere |
| 10 | -2.98 | 0.04 | air | asphere |
| 11 | 9.837 | 0.586 | 1.566 / 37.4 | element 5, asphere |
| 12 | 1.839 | 2 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 3.71 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.68674 | -5.1051E-04 | 4.1743E-03 | -4.6314E-03 | 5.7883E-04 | -1.984E-04 | 0 | 0 |
| 2 | -56.95 | 1.0488E-02 | -4.2618E-03 | 1.6658E-03 | -1.6959E-03 | 1.3562E-04 | 0 | 0 |
| 4 | -30.105 | -1.1315E-01 | 1.414E-01 | -8.1689E-02 | 2.6897E-02 | -4.6262E-03 | 2.5941E-04 | 0 |
| 5 | -8.8732 | -1.2901E-01 | 1.2823E-01 | -5.2762E-02 | 6.241E-03 | 2.7953E-03 | -1.1153E-03 | 1.0443E-04 |
| 7 | -3.0599 | -5.0104E-02 | -2.5609E-03 | 2.6136E-02 | -1.5201E-02 | 4.3035E-03 | -5.435E-04 | 7.0862E-06 |
| 8 | 38.161 | 3.4428E-02 | -1.1559E-01 | 1.2665E-01 | -6.8049E-02 | 2.0835E-02 | -3.195E-03 | 1.4868E-04 |
| 9 | -97.706 | 7.7614E-02 | -1.5216E-01 | 1.414E-01 | -6.7211E-02 | 1.7309E-02 | -2.3674E-03 | 1.3526E-04 |
| 10 | -26.316 | 9.1962E-03 | -7.5189E-02 | 1.0325E-01 | -6.326E-02 | 1.9905E-02 | -3.2014E-03 | 2.2127E-04 |
| 11 | 19.811 | 5.3249E-02 | -1.7085E-01 | 2.2452E-01 | -1.5572E-01 | 5.9324E-02 | -1.1654E-02 | 9.241E-04 |
| 12 | -9.8748 | 9.4626E-02 | -1.4222E-01 | 1.5136E-01 | -1.0367E-01 | 4.2269E-02 | -9.2229E-03 | 8.2864E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.56 | mm | 0.0342 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.23 | mm | 0.0498 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.79 | mm | 0.0223 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.62 | mm | 0.037 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.77 | mm | 0.0302 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.11 | mm | 0.0329 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
