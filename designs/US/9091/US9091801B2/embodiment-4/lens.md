# Miniature camera lens, 5 elements, 3.73 mm, f/2.65

- lens: US9091801B2/embodiment-4
- source: US9091801B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.73
- f_number: 2.65
- half_field_deg: 36.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens system".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.73 mm at f/2.65, with a half field
of 36.7 degrees.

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
- Half field: 36.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.733 | 0.43 | 1.544 / 55.9 | element 1, asphere |
| 2 | 29.851 | -0.023 | air | asphere |
| 3 | infinity | 0.075 | air | stop |
| 4 | -4.449 | 0.265 | 1.65 / 21.4 | element 2, asphere |
| 5 | -4.538 | 0.1 | air | asphere |
| 6 | 1.919 | 0.265 | 1.65 / 21.4 | element 3, asphere |
| 7 | 1.389 | 0.626 | air | asphere |
| 8 | 9.239 | 0.473 | 1.544 / 55.9 | element 4, asphere |
| 9 | 10.768 | 0.436 | air | asphere |
| 10 | 1.676 | 0.67 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.367 | 0.5 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.285 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -2.9017 | -2.9294E-02 | -5.4082E-02 | -1.9839E-01 | -1.0167E-01 | 3.1752E-01 | -7.2238E-02 |
| 2 | -1 | -4.2194E-01 | 1.1265E-01 | 1.525E+00 | -3.2149E+00 | 2.0735E+00 | 0 |
| 4 | 10 | -9.1726E-02 | 4.8417E-01 | 2.2492E-01 | -1.2534E+00 | 9.1811E-01 | -6.4397E-06 |
| 5 | 6.4894 | 2.2789E-01 | 5.0401E-02 | -5.1424E-01 | 2.0546E-01 | 4.8716E-02 | 0 |
| 6 | -1 | -7.907E-02 | -2.8845E-02 | -2.9314E-01 | 5.3426E-01 | -4.583E-01 | 0 |
| 7 | -4.377 | 1.188E-02 | 3.699E-02 | -1.0312E-01 | 2.5821E-02 | 1.7964E-01 | -1.3175E-01 |
| 8 | -1 | -4.6578E-02 | -5.9068E-03 | -2.9456E-02 | 5.6902E-02 | -4.8857E-02 | 1.3936E-02 |
| 9 | 10 | -1.6222E-01 | 1.0193E-01 | -4.6542E-02 | 1.1395E-02 | 2.7572E-04 | -6.3425E-04 |
| 10 | -1 | -2.6675E-01 | 2.5325E-02 | 1.8499E-02 | -3.8829E-03 | -1.2181E-04 | 4.7246E-05 |
| 11 | -1 | -2.1287E-01 | 6.2549E-02 | -1.7148E-02 | 3.3719E-03 | -4.0621E-04 | 2.1868E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.73 | mm | 0.0149 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.36 | mm | 0.0269 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1922.33 | mm | 15.4 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -9.64 | mm | 0.0771 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 107.81 | mm | 0.862 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -57.79 | mm | 0.462 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element2` (calculated 2017.73): nearly powerless 2nd element (printed
  1922.33, calc 2018), sensitive to rounded values.
