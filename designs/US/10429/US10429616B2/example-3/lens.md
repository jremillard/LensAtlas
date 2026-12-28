# Miniature camera lens, 5 elements, 3.9 mm, f/2.25

- lens: US10429616B2/example-3
- source: US10429616B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.9
- f_number: 2.25
- half_field_deg: 39.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 3.9 mm at f/2.25, with a half field of 39.4 degrees.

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
- Half field: 39.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.235 | air | stop |
| 2 | 1.5246 | 0.544 | 1.544 / 55.86 | element 1, asphere |
| 3 | 5.4851 | 0.04 | air | asphere |
| 4 | 3.434 | 0.24 | 1.65 / 21.54 | element 2, asphere |
| 5 | 2.136 | 0.334 | air | asphere |
| 6 | 10.7676 | 0.457 | 1.535 / 55.66 | element 3, asphere |
| 7 | -200 | 0.424 | air | asphere |
| 8 | -4.724 | 0.597 | 1.535 / 55.66 | element 4, asphere |
| 9 | -1.1703 | 0.166 | air | asphere |
| 10 | -7.7275 | 0.7 | 1.535 / 55.66 | element 5, asphere |
| 11 | 1.3457 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.43653 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 5.965788E-03 | -4.259745E-02 | 9.262561E-02 | -8.437085E-02 | 0 | 0 | 0 |
| 3 | 0 | -3.904468E-01 | 9.961244E-01 | -1.222717E+00 | 5.116779E-01 | 0 | 0 | 0 |
| 4 | 0 | -4.76913E-01 | 1.263878E+00 | -1.534201E+00 | 6.859739E-01 | 0 | 0 | 0 |
| 5 | 0 | -1.770315E-01 | 5.335076E-01 | -5.708824E-01 | 2.867518E-01 | 0 | 0 | 0 |
| 6 | 0 | -1.398482E-01 | 3.408424E-02 | -5.77223E-03 | -1.027615E-02 | 5.290532E-02 | 0 | 0 |
| 7 | 0 | -7.015717E-02 | -1.179972E-01 | 1.615642E-01 | -1.475939E-01 | 6.936953E-02 | 0 | 0 |
| 8 | 0 | 8.929992E-02 | -2.25259E-01 | 3.181359E-01 | -3.788393E-01 | 2.790644E-01 | -1.105173E-01 | 1.786434E-02 |
| 9 | -5.97516 | -1.517063E-01 | 2.440136E-01 | -2.965473E-01 | 2.409682E-01 | -1.072198E-01 | 2.374075E-02 | -2.066682E-03 |
| 10 | 0 | -1.35822E-01 | 2.173619E-02 | 2.875281E-02 | -1.360741E-02 | 2.274175E-03 | -1.28465E-04 | -1.148335E-06 |
| 11 | -7.953296 | -8.954259E-02 | 3.89407E-02 | -1.317083E-02 | 2.993411E-03 | -4.431562E-04 | 3.755446E-05 | -1.339408E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.9 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.4 deg | 3.26 | mm | 0.0652 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
