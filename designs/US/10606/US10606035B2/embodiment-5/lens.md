# Miniature camera lens, 7 elements, 3.94 mm, f/1.7

- lens: US10606035B2/embodiment-5
- source: US10606035B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.94
- f_number: 1.7
- half_field_deg: 38.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens
assembly, imaging apparatus and electronic device". It has 7 elements and 14 aspheric surfaces. The
focal length is 3.94 mm at f/1.7, with a half field of 38.6 degrees.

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
- Half field: 38.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.411 | air | stop |
| 2 | 1.737 | 0.598 | 1.545 / 56 | element 1, asphere |
| 3 | 7.178 | 0.05 | air | asphere |
| 4 | 4.907 | 0.23 | 1.66 / 20.4 | element 2, asphere |
| 5 | 2.697 | 0.242 | air | asphere |
| 6 | 3.474 | 0.293 | 1.544 / 56 | element 3, asphere |
| 7 | 4.906 | 0.246 | air | asphere |
| 8 | 9.195 | 0.448 | 1.66 / 20.4 | element 4, asphere |
| 9 | 7.582 | 0.159 | air | asphere |
| 10 | -2.959 | 0.546 | 1.547 / 52.9 | element 5, asphere |
| 11 | -1.466 | 0.05 | air | asphere |
| 12 | 3.629 | 0.35 | 1.642 / 21.3 | element 6, asphere |
| 13 | 2.475 | 0.35 | air | asphere |
| 14 | 1.81 | 0.36 | 1.544 / 56 | element 7, asphere |
| 15 | 1.123 | 0.5 | air | asphere |
| 16 | infinity | 0.21 | 1.517 / 64.2 |  |
| 17 | infinity | 0.388 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.10042 | -5.4966E-03 | 2.2588E-02 | -4.8802E-02 | 5.019E-02 | -2.3903E-02 | 0 | 0 |
| 3 | -26.892 | -2.7792E-02 | 5.8394E-02 | -1.138E-01 | 7.7993E-02 | -2.1053E-02 | 0 | 0 |
| 4 | -90 | 1.006E-02 | -3.0093E-02 | -1.1833E-03 | 6.8447E-03 | 2.4728E-02 | -9.9454E-03 | 0 |
| 5 | -16.466 | 4.4515E-02 | -6.9434E-02 | 5.5014E-02 | -2.7778E-02 | 3.1595E-02 | 0 | 0 |
| 6 | -23.238 | 2.1767E-03 | 9.2372E-03 | -1.6688E-01 | 1.066E-01 | 0 | 0 | 0 |
| 7 | -90 | 4.5801E-03 | -1.3826E-02 | -9.5541E-02 | 5.9207E-02 | 0 | 0 | 0 |
| 8 | 34.909 | -1.5161E-01 | 3.3927E-02 | -4.3321E-02 | 4.6448E-03 | 4.2287E-03 | 3.9429E-03 | 0 |
| 9 | -75.249 | -1.0668E-01 | 5.3195E-02 | -5.9052E-02 | 2.9796E-02 | -4.6891E-03 | -3.0021E-03 | 1.9547E-03 |
| 10 | -0.3716 | -3.95E-02 | 1.1021E-01 | -7.6836E-02 | 2.3148E-02 | 9.9355E-04 | -1.2062E-03 | 0 |
| 11 | -1.1327 | -4.69E-02 | 1.3889E-01 | -1.4182E-01 | 9.2356E-02 | -2.7016E-02 | 2.1408E-03 | 1.984E-04 |
| 12 | 1.7314 | -1.0069E-01 | 6.4311E-02 | -7.505E-02 | 4.2233E-02 | -1.5854E-02 | 3.4273E-03 | -2.8306E-04 |
| 13 | -4.2107 | -8.9882E-02 | 4.9731E-02 | -3.1373E-02 | 1.0617E-02 | -1.8922E-03 | 1.8001E-04 | -8.006E-06 |
| 14 | -14.495 | -2.2346E-01 | 7.87E-02 | -1.2597E-02 | 1.4587E-03 | -2.2403E-04 | 2.8918E-05 | -1.5088E-06 |
| 15 | -5.5865 | -1.634E-01 | 8.4378E-02 | -3.5495E-02 | 1.0245E-02 | -1.807E-03 | 1.7223E-04 | -6.6932E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.94 | mm | 0.0158 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.05 | mm | 0.0324 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.46 | mm | 0.0757 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 20.4 | mm | 0.163 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -73.62 | mm | 0.589 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.7 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -13.75 | mm | 0.11 | printed | TABLE-US-00012 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -6.67 | mm | 0.0534 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
