# Miniature camera lens, 5 elements, 1.57 mm, f/2.05

- lens: US8908288B2/embodiment-1
- source: US8908288B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.57
- f_number: 2.05
- half_field_deg: 44
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 1.57 mm at f/2.05, with a
half field of 44 degrees.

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
- Half field: 44.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.325 | 0.315 | 1.634 / 23.8 | element 1, asphere |
| 2 | 2.367 | 0.305 | air | asphere |
| 3 | infinity | -0.022 | air | stop |
| 4 | 2.059 | 0.375 | 1.544 / 55.9 | element 2, asphere |
| 5 | -4.784 | 0.094 | air | asphere |
| 6 | -5.088 | 0.25 | 1.634 / 23.8 | element 3, asphere |
| 7 | 3.137 | 0.062 | air | asphere |
| 8 | -2.801 | 0.526 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.418 | 0.03 | air | asphere |
| 10 | 1.374 | 0.3 | 1.535 / 56.3 | element 5, asphere |
| 11 | 0.418 | 0.3 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.075 | air |  |
| 14 | infinity | 0.4 | 1.517 / 64.2 |  |
| 15 | infinity | 0.074 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -3.1449 | 2.9567E-01 | 2.4295E-01 | -1.3594E+00 | 3.521E+00 | -2.9787E+00 | 0 | 0 |
| 2 | -90 | 1.5115E+00 | -6.2208E+00 | 2.6253E+01 | -5.417E+01 | 3.576E+01 | 0 | 0 |
| 4 | -42.391 | 4.6594E-01 | -2.4755E+00 | 1.0421E+00 | -3.3384E+01 | -6.7484E-08 | 0 | 0 |
| 5 | -5.5104 | -1.5038E+00 | -1.7287E+00 | -2.4276E+00 | 6.5333E+00 | 1.0493E-06 | -4.2245E-06 | 0 |
| 6 | -6.1106 | -2.6808E+00 | 2.274E+00 | -4.7266E+01 | 2.7326E+02 | -3.8695E+02 | 6.7945E-07 | 0 |
| 7 | 0.76656 | -9.8526E-01 | 1.65E+00 | -2.8593E+00 | -1.3481E-01 | 0 | 0 | 0 |
| 8 | 15 | 5.6554E-01 | -4.4391E-01 | 1.5722E+00 | -1.274E+01 | 4.3128E+01 | -6.7678E+01 | 4.0885E+01 |
| 9 | -3.4717 | -1.5368E+00 | 6.3198E+00 | -2.4335E+01 | 5.9223E+01 | -6.1656E+01 | 2.1204E+01 | 0 |
| 10 | -3.9189 | -3.0798E-01 | -8.854E-01 | 2.2164E+00 | -2.4745E+00 | 1.6981E+00 | -6.6056E-01 | 1.0817E-01 |
| 11 | -4.6381 | -2.2036E-01 | -2.5501E-01 | 6.8398E-01 | -8.2286E-01 | 5.8512E-01 | -2.298E-01 | 3.7554E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.57 | mm | 0.00628 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 52.71 | mm | 0.422 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.7 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.03 | mm | 0.0242 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 0.84 | mm | 0.00672 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.26 | mm | 0.0101 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
