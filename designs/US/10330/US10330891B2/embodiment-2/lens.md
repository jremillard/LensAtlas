# Miniature camera lens, 6 elements, 2.85 mm, f/2.15

- lens: US10330891B2/embodiment-2
- source: US10330891B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.85
- f_number: 2.15
- half_field_deg: 43.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image lens assembly,
image capturing device and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 2.85 mm at f/2.15, with a half field of 43.7 degrees.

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
- Half field: 43.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.587 | 0.41 | 1.544 / 55.9 | element 1, asphere |
| 2 | 2.866 | 0.139 | air | asphere |
| 3 | infinity | 0.066 | air | stop |
| 4 | 100 | 0.341 | 1.544 / 55.9 | element 2, asphere |
| 5 | -2.729 | 0.039 | air | asphere |
| 6 | -6.539 | 0.245 | 1.66 / 20.4 | element 3, asphere |
| 7 | 6.334 | 0.115 | air | asphere |
| 8 | 1.646 | 0.27 | 1.544 / 55.9 | element 4, asphere |
| 9 | 2.075 | 0.374 | air | asphere |
| 10 | -1.593 | 0.825 | 1.544 / 55.9 | element 5, asphere |
| 11 | -0.699 | 0.04 | air | asphere |
| 12 | 2.986 | 0.596 | 1.639 / 23.5 | element 6, asphere |
| 13 | 0.825 | 0.6 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.226 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.0060216 | -6.0877E-03 | -7.8322E-02 | 1.8561E-01 | -4.3665E-01 | 2.5036E-01 | 0 | 0 |
| 2 | -41.194 | 1.4026E-01 | -3.7638E-01 | 1.3267E-02 | 3.2456E-01 | 0 | 0 | 0 |
| 4 | 28.63 | -1.4643E-01 | -2.3012E-02 | -3.2438E-01 | 7.102E-01 | 0 | 0 | 0 |
| 5 | -3.029 | 4.0501E-02 | -1.2263E+00 | 2.6001E+00 | -2.7647E+00 | 1.1124E+00 | 0 | 0 |
| 6 | -80.646 | 1.4281E-01 | -7.6316E-01 | 7.1938E-02 | 1.7924E+00 | -2.5682E+00 | 0 | 0 |
| 7 | -42.57 | -1.7363E-01 | 8.6569E-01 | -2.7291E+00 | 4.2459E+00 | -3.6142E+00 | 1.3085E+00 | 0 |
| 8 | -27.75 | 2.3826E-02 | -9.2614E-01 | 2.2116E+00 | -3.2957E+00 | 2.4462E+00 | -6.594E-01 | 0 |
| 9 | -25.016 | 5.7401E-02 | -4.3257E-01 | 6.1584E-01 | -5.2471E-01 | 2.2381E-01 | -3.8801E-02 | 0 |
| 10 | -0.59725 | -7.4731E-02 | 6.286E-01 | -1.7354E+00 | 2.7403E+00 | -2.3844E+00 | 1.0478E+00 | -1.8032E-01 |
| 11 | -1.3625 | 1.9348E-01 | -2.8364E-01 | 1.167E-01 | 5.0526E-02 | -1.0386E-01 | 6.2737E-02 | -1.2502E-02 |
| 12 | -89.787 | 1.1273E-01 | -1.6219E-01 | 8.6218E-02 | -2.2661E-02 | 2.136E-03 | 1.6677E-04 | -3.2486E-05 |
| 13 | -6.5882 | -1.7134E-03 | -2.2336E-02 | 1E-02 | -2.0385E-03 | 1.717E-04 | -9.4418E-07 | -4.2277E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.85 | mm | 0.0114 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.88 | mm | 0.047 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.89 | mm | 0.0391 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.84 | mm | 0.0387 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 12 | mm | 0.096 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.73 | mm | 0.0138 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
