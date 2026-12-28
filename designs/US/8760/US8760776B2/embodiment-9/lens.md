# Miniature camera lens, 4 elements, 2.68 mm, f/2.45

- lens: US8760776B2/embodiment-9
- source: US8760776B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.68
- f_number: 2.45
- half_field_deg: 33.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
assembly having four lenses". It has 4 elements and 8 aspheric surfaces. The focal length is 2.68 mm
at f/2.45, with a half field of 33.6 degrees.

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
- Half field: 33.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.12 | air | stop |
| 2 | 1.0979 | 0.489 | 1.544 / 55.9 | element 1, asphere |
| 3 | -10.3951 | 0.061 | air | asphere |
| 4 | -100 | 0.246 | 1.634 / 23.8 | element 2, asphere |
| 5 | 2.15533 | 0.419 | air | asphere |
| 6 | -1.38855 | 0.441 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.6247 | 0.029 | air | asphere |
| 8 | 6.9909 | 0.435 | 1.544 / 55.9 | element 4, asphere |
| 9 | 0.80794 | 0.3 | air | asphere |
| 10 | infinity | 0.3 | 1.516 / 64.1 |  |
| 11 | infinity | 0.513 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.394608 | 4.14793E-03 | -3.40978E-02 | -4.52248E-02 | -1.19632E+00 | 0 | 0 | 0 |
| 3 | 10 | 3.05774E-02 | -1.65968E+00 | 2.82579E+00 | -2.10765E+00 | 0 | 0 | 0 |
| 4 | 10 | 1.56358E-01 | -1.72785E+00 | 1.39105E+00 | 6.09007E+00 | -7.30986E+00 | 0 | 0 |
| 5 | 7.51887 | 2.56841E-01 | -9.83682E-01 | 1.46537E+00 | 0 | 0 | 0 | 0 |
| 6 | -5.92194 | 1.978E-02 | -5.59768E-01 | 2.40564E+00 | -5.42063E+00 | 4.14466E+00 | 3.1945E+00 | -7.48152E+00 |
| 7 | -3.56023 | -2.78827E-01 | 3.74186E-01 | -1.83543E-01 | 4.00056E-01 | 1.75407E-01 | -8.37997E-01 | 3.41791E-01 |
| 8 | -13.262 | -3.0578E-01 | 1.9435E-01 | -7.18592E-03 | -1.17461E-02 | -4.58997E-03 | 1.61447E-03 | 3.06477E-04 |
| 9 | -9.1754 | -2.37814E-01 | 1.68099E-01 | -1.07037E-01 | 3.35974E-02 | 3.21565E-04 | -3.75036E-03 | 8.98165E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.68 | mm | 0.0107 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.85 | mm | 0.0148 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.32 | mm | 0.0266 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.73 | mm | 0.0138 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.72 | mm | 0.0138 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
