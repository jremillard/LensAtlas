# Zoom lens, 6 elements, 5.4 mm, f/2.96

- lens: US6229655B1/example-3
- source: US6229655B1
- example: Example 3, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.4
- f_number: 2.96
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 6 elements and 3
aspheric surfaces. The focal length is 5.4 mm at f/2.96.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.551 | 1.213 | 1.7545 / 51.57 | element 1 |
| 2 | 6.152 | 2.23 | air |  |
| 3 | 21.819 | 1.4 | 1.5251 / 56.38 | element 2, asphere |
| 4 | 6.113 | 1.835 | air |  |
| 5 | 7.256 | 2.216 | 1.69961 / 26.6 | element 3 |
| 6 | 11.287 | 13.126 | air |  |
| 7 | infinity | 1.5 | air | stop |
| 8 | 5.207 | 2.259 | 1.61213 / 58.19 | element 4 |
| 9 | -9.24 | 0.467 | air |  |
| 10 | -5.774 | 1.43 | 1.5834 / 30.23 | element 5, asphere |
| 11 | 9.548 | 0.601 | air |  |
| 12 | 22.409 | 1.984 | 1.5251 / 56.38 | element 6, asphere |
| 13 | -8.485 | 1 | air |  |
| 14 | infinity | 3.4 | 1.54426 / 69.6 |  |
| 15 | infinity | 5.837515 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 1.9262E-04 | 3.4894E-06 | 1.2515E-07 |
| 10 | 0 | 4.3913E-04 | 3.3312E-05 | 2.4577E-06 |
| 12 | 0 | -2.2305E-03 | -1.1486E-05 | -1.5332E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.4 | mm | 0.051 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
