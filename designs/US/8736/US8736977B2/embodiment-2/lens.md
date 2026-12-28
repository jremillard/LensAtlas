# Miniature camera lens, 5 elements, 6.02 mm, f/2.85

- lens: US8736977B2/embodiment-2
- source: US8736977B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.02
- f_number: 2.85
- half_field_deg: 32.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 6.02 mm at f/2.85, with a
half field of 32.9 degrees.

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
- Half field: 32.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.019 | air | stop |
| 2 | 4.0251 | 0.687 | 1.544 / 55.9 | element 1, asphere |
| 3 | -9.4732 | 0.176 | air | asphere |
| 4 | -15.9296 | 0.399 | 1.64 / 23.3 | element 2, asphere |
| 5 | -34.7848 | 1.217 | air | asphere |
| 6 | -1.40686 | 0.37 | 1.64 / 23.3 | element 3, asphere |
| 7 | -2.63794 | 0.071 | air | asphere |
| 8 | -4.5546 | 1.416 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.80099 | 0.03 | air | asphere |
| 10 | 2.47356 | 0.887 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.73048 | 1 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.7 | air |  |
| 14 | infinity | 0.5 | 1.517 / 64.2 |  |
| 15 | infinity | 0.998 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -6.20292 | 3.33698E-04 | -8.93721E-03 | 1.09901E-03 | -2.94827E-03 | 0 | 0 | 0 |
| 3 | 4.43229 | -2.23322E-02 | -8.80419E-03 | -4.0283E-03 | 6.40978E-04 | 0 | 0 | 0 |
| 4 | 1 | -2.26009E-02 | -1.115E-02 | -2.37146E-03 | 0 | 0 | 0 | 0 |
| 5 | -83.2127 | -2.97953E-02 | -1.05333E-02 | -2.06861E-03 | 0 | 0 | 0 | 0 |
| 6 | -0.367259 | -4.37862E-02 | 1.97694E-02 | -9.59722E-05 | 2.10464E-03 | 0 | 0 | 0 |
| 7 | 0.441088 | -3.13049E-03 | 7.79546E-03 | 1.22716E-03 | -3.54441E-05 | 0 | 0 | 0 |
| 8 | 0.375275 | 5.03488E-02 | -2.7885E-02 | 1.043E-02 | -2.49331E-03 | 2.46238E-04 | 0 | 0 |
| 9 | -0.551643 | 2.42084E-02 | -1.21665E-03 | 5.54341E-04 | -3.28727E-04 | 1.31142E-04 | -2.93999E-05 | 2.48451E-06 |
| 10 | -1.2227 | -4.2323E-02 | 6.93989E-03 | -8.92379E-04 | 6.63187E-05 | -4.1293E-06 | 1.57321E-07 | 0 |
| 11 | -4.09418 | -2.32675E-02 | 3.49132E-03 | -4.28766E-04 | 2.19738E-05 | -1.66651E-07 | -2.46886E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.02 | mm | 0.0241 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.29 | mm | 0.0423 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -46.32 | mm | 0.371 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.34 | mm | 0.0427 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.63 | mm | 0.037 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -18.27 | mm | 0.146 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
