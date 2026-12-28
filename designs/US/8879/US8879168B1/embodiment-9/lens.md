# Miniature camera lens, 4 elements, 1.08 mm, f/2.45

- lens: US8879168B1/embodiment-9
- source: US8879168B1
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.08
- f_number: 2.45
- half_field_deg: 43.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system,
imaging device and mobile terminal". It has 4 elements and 8 aspheric surfaces. The focal length is
1.08 mm at f/2.45, with a half field of 43.8 degrees.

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
- Half field: 43.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.005 | air | stop |
| 2 | 3.007 | 0.351 | 1.544 / 55.9 | element 1, asphere |
| 3 | -0.607 | 0.013 | air | asphere |
| 4 | -22.416 | 0.15 | 1.634 / 23.8 | element 2, asphere |
| 5 | 1.695 | 0.115 | air | asphere |
| 6 | -0.558 | 0.4 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.376 | 0.05 | air | asphere |
| 8 | 0.76 | 0.238 | 1.634 / 23.8 | element 4, asphere |
| 9 | 0.402 | 0.4 | air | asphere |
| 10 | infinity | 0.145 | 1.517 / 64.2 |  |
| 11 | infinity | 0.051 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -10.034 | -1.5483E-01 | -4.2982E+01 | 6.8786E+02 | -5.1269E+03 | 0 | 0 | 0 |
| 3 | -22.871 | -1.4788E+01 | 1.6714E+02 | -1.111E+03 | 3.2094E+03 | 0 | 0 | 0 |
| 4 | 41.715 | -5.8492E+00 | -7.1804E+00 | 4.2356E+02 | -2.8529E+03 | 7.2078E+03 | 2.6674E-06 | 0 |
| 5 | -3.6316 | -6.7192E-01 | -1.2857E+01 | 6.2487E+01 | -1.394E+02 | 0 | 0 | 0 |
| 6 | -1.6921 | 2.5307E-01 | 5.7831E+01 | -6.1701E+02 | 3.1171E+03 | -8.2016E+03 | 1.0339E+04 | -4.904E+03 |
| 7 | -1.658 | -1.7784E+00 | 1.881E+01 | -1.2623E+02 | 5.4323E+02 | -9.8873E+02 | 6.0142E+02 | 0 |
| 8 | -18.86 | 7.5597E-01 | -1.4736E+01 | 7.2513E+01 | -1.9159E+02 | 2.5617E+02 | -1.6301E+02 | 3.9268E+01 |
| 9 | -3.5662 | -1.3913E+00 | 2.5323E+00 | -1.1998E+00 | -5.1466E+00 | 8.4214E+00 | -4.2941E+00 | 6.5551E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.08 | mm | 0.006 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 0.96 | mm | 0.00768 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.48 | mm | 0.0198 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.19 | mm | 0.00952 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.81 | mm | 0.0145 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
