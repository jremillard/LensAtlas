# Miniature camera lens, 5 elements, 2.97 mm, f/2.6

- lens: US8649115B2/embodiment-5
- source: US8649115B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.97
- f_number: 2.6
- half_field_deg: 41.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image lens assembly".
It has 5 elements and 10 aspheric surfaces. The focal length is 2.97 mm at f/2.6, with a half field
of 41.6 degrees.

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
- Half field: 41.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.672 | 0.365 | 1.523 / 51.5 | element 1, asphere |
| 2 | -2.225 | -0.09 | air | asphere |
| 3 | infinity | 0.289 | air | stop |
| 4 | -3.357 | 0.291 | 1.65 / 21.4 | element 2, asphere |
| 5 | -4.228 | 0.439 | air | asphere |
| 6 | -1.323 | 0.24 | 1.65 / 21.4 | element 3, asphere |
| 7 | -2.98 | 0.05 | air | asphere |
| 8 | -2.78 | 0.733 | 1.53 / 55.8 | element 4, asphere |
| 9 | -0.788 | 0.05 | air | asphere |
| 10 | 1.47 | 0.465 | 1.53 / 55.8 | element 5, asphere |
| 11 | 0.679 | 0.85 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.509 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -4.2144 | -1.5887E-01 | -2.0888E-01 | 9.1934E-02 | -6.7001E-01 | 3.5259E-02 | -7.8807E-02 |
| 2 | -14.068 | -2.4934E-01 | -9.5908E-02 | -1.4951E-01 | 2.2085E-01 | -2.9449E-01 | 1.4814E-01 |
| 4 | -50 | 6.0626E-03 | -2.3276E-01 | 4.0814E-01 | -1.0164E+00 | 1.2848E+00 | -3.2624E-01 |
| 5 | -43.988 | 3.106E-02 | -3.6882E-01 | 3.4261E-01 | -4.5607E-01 | 2.1951E-01 | 1.7411E-01 |
| 6 | -2.6397 | -1.7078E-01 | -9.7194E-02 | -3.4457E-02 | 5.0041E-01 | -2.5229E-01 | 0 |
| 7 | -1 | 6.7403E-03 | -8.2238E-02 | 1.5113E-01 | -3.5488E-02 | -6.3227E-03 | 0 |
| 8 | 3.6416 | 1.0832E-01 | 1.1441E-01 | -2.4471E-01 | 2.6695E-01 | -1.3626E-01 | 2.8667E-02 |
| 9 | -3.3502 | -2.1432E-01 | 2.462E-01 | -1.514E-01 | 6.4677E-02 | 7.3531E-04 | -5.4792E-03 |
| 10 | -4.8133 | -5.0164E-02 | 1.0477E-02 | -3.9182E-04 | -1.0055E-05 | -2.7319E-05 | 3.6627E-06 |
| 11 | -3.711 | -6.1378E-02 | 2.4212E-02 | -8.0109E-03 | 1.7591E-03 | -2.1551E-04 | 1.0838E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.97 | mm | 0.0119 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.93 | mm | 0.0234 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -28.88 | mm | 0.231 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.89 | mm | 0.0311 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.84 | mm | 0.0147 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.99 | mm | 0.0239 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
