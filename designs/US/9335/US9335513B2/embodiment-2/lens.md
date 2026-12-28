# Miniature camera lens, 7 elements, 4.61 mm, f/7

- lens: US9335513B2/embodiment-2
- source: US9335513B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.61
- f_number: 7
- half_field_deg: 38.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image capturing
lenses". It has 7 elements and 14 aspheric surfaces. The focal length is 4.61 mm at f/7, with a half
field of 38.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.20616 | 1.973 | 1.544 / 55.9 | element 1, asphere |
| 2 | 1.253346 | 1.768 | air | asphere |
| 3 | 14.477784 | 0.769 | 1.65 / 21.4 | element 2, asphere |
| 4 | 11.572322 | 0.568 | air | asphere |
| 5 | -41.40968 | 0.992 | 1.535 / 56.3 | element 3, asphere |
| 6 | 39.630857 | 0.114 | air | asphere |
| 7 | infinity | 0.107 | air | stop |
| 8 | 13.978532 | 0.788 | 1.544 / 55.9 | element 4, asphere |
| 9 | 12.044478 | 0.207 | air | asphere |
| 10 | 2.424643 | 1.206 | 1.544 / 55.9 | element 5, asphere |
| 11 | -8.127308 | 0.15 | air | asphere |
| 12 | 4.298053 | 0.6 | 1.65 / 21.4 | element 6, asphere |
| 13 | 1.921967 | 0.647 | air | asphere |
| 14 | 1.433808 | 1.4 | 1.544 / 55.9 | element 7, asphere |
| 15 | 2.212476 | 0.55 | air | asphere |
| 16 | infinity | 0.4 | 1.517 / 64.2 |  |
| 17 | infinity | 0.904 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.880549 | -1.73797E-03 | 1.98684E-03 | -3.90415E-04 | 1.77097E-05 | 0 |
| 2 | -2.13593 | 9.54804E-02 | -2.84402E-02 | 2.24684E-03 | 0 | 0 |
| 3 | 23.6465 | 1.3498E-03 | -2.46154E-04 | -3.86078E-04 | -3.23989E-06 | 0 |
| 4 | -17.2132 | -7.11759E-03 | -1.03894E-03 | 1.43932E-03 | 0 | 0 |
| 5 | 50 | -8.89742E-02 | -7.98074E-03 | 5.16887E-02 | -2.66E-02 | 0 |
| 6 | -100 | -1.48314E-01 | -8.84638E-02 | 6.42E-01 | -1.35568E+00 | 0 |
| 8 | 50 | -3.13903E-02 | -2.03299E+00 | 1.53431E+01 | -4.29502E+01 | 0 |
| 9 | 44.6152 | -1.94943E-01 | -1.41164E-02 | 3.58467E-03 | 2.91847E-02 | 0 |
| 10 | -12.1157 | -6.68441E-02 | -1.8008E-02 | -1.90471E-02 | 0 | 0 |
| 11 | 31.4795 | -9.15225E-02 | 2.24093E-02 | -3.57962E-03 | 0 | 0 |
| 12 | -24.7288 | -7.78137E-02 | 7.31816E-03 | 3.47773E-03 | -9.16531E-04 | 0 |
| 13 | -11.61 | -1.8051E-02 | 6.90744E-04 | -1.86583E-04 | 6.83644E-06 | -1.14494E-07 |
| 14 | -5.59566 | -6.27769E-04 | -3.48857E-04 | 3.72209E-04 | -3.16997E-05 | 0 |
| 15 | -50 | -3.90311E-03 | -7.3543E-04 | 3.8326E-04 | -1.17201E-05 | -1.12308E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.61 | mm | 0.0184 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -19.74 | mm | 0.158 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -99.08 | mm | 0.793 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -37.72 | mm | 0.302 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -186.8 | mm | 1.49 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.58 | mm | 0.0286 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.94 | mm | 0.0475 | printed | TABLE-US-00003 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 4.58 | mm | 0.0366 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
