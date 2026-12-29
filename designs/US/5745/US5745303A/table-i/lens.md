# Zoom lens, 2 elements, 25.99 to 35.02 mm, f/9.6 to 11.3

- lens: US5745303A/table-i
- source: US5745303A
- example: Table I, in text.md
- type: zoom lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 25.99 to 35.02
- f_number: 9.6 to 11.3
- half_field_deg: 39.75 to 31.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens system". It has 2 elements
and 3 aspheric surfaces. The focal length is 25.99 to 35.02 mm at f/9.6 to 11.3, with a half field
of 39.75 to 31.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.7 behind surface 4, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d4 |
|---|---|---|---|---|---|
| 1 | 25.99 | 9.6 | 39.75 | 6.241 | 26.876383 |
| 2 | 30.17 | 10.4 | 35.75 | 3.683 | 29.077221 |
| 3 | 35.02 | 11.3 | 31.7 | 1.482 | 31.628617 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.87 | 1.5 | 1.5384 / 40.3 | element 1 |
| 2 | 11.12 | d2 | air | asphere |
| 3 | 3.857 | 1.989 | 1.49116 / 57.6 | element 2, asphere |
| 4 | 6.329 | d4 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0.38532 | 1.8159E-04 | -1.6433E-06 | 0 | 0 |
| 3 | 0.61779 | 2.1049E-05 | 5.9517E-05 | -3.9998E-06 | 8.5211E-07 |
| 4 | 0.948097 | 3.9092E-03 | 5.2926E-04 | 1.0751E-04 | 1.4736E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.99 | mm | 0.104 | printed | lens table of Table I in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 26.87 | mm | 0.107 | printed | lens table of Table I in text.md |
| f_2 | focal length | position 2 | 30.17 | mm | 0.121 | printed | lens table of Table I in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 29.07 | mm | 0.116 | printed | lens table of Table I in text.md |
| f_3 | focal length | position 3 | 35.02 | mm | 0.14 | printed | lens table of Table I in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 31.62 | mm | 0.126 | printed | lens table of Table I in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent says that the stop is approximately 0.7 mm behind surface 4.
