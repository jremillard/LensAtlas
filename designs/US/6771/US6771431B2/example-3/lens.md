# Zoom lens, 9 elements, 1 to 2.87 mm, f/2.79 to 4.8

- lens: US6771431B2/example-3
- source: US6771431B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2.87
- f_number: 2.79 to 4.8
- half_field_deg: 31.35 to 11.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and camera equipped with zoom
lens". It has 9 elements and one aspheric surface. The focal length is 1 to 2.87 mm at f/2.79 to
4.8, with a half field of 31.35 to 11.95 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d14 | d19 |
|---|---|---|---|---|---|---|
| 1 | 1 | 2.79 | 31.35 | 2.62 | 0.66 | 0.419441 |
| 2 | 2.09 | not given | not given | 0.84 | 2.3 | 0.420057 |
| 3 | 2.87 | 4.8 | 11.95 | 0.39 | 3.49 | 0.422333 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.422 | 0.73 | 1.603112 / 60.6 | element 1 |
| 2 | -24.867 | 0.07 | air |  |
| 3 | 3.755 | 0.15 | 1.712995 / 53.9 | element 2 |
| 4 | 1.79 | 0.53 | air |  |
| 5 | -5.084 | 0.15 | 1.670029 / 47.2 | element 3 |
| 6 | 1.447 | 0.38 | air |  |
| 7 | 1.789 | 0.33 | 1.805181 / 25.4 | element 4 |
| 8 | 2.775 | d8 | air |  |
| 9 | 0.885 | 0.4 | 1.7433 / 49.3 | element 5, asphere |
| 10 | 0.836 | 0.18 | air |  |
| 11 | infinity | 0.09 | air | stop |
| 12 | 3.946 | 0.36 | 1.696797 / 55.5 | element 6 |
| 13 | -1.178 | 0.09 | 1.84666 / 23.9 | element 7 |
| 14 | -2.204 | d14 | air |  |
| 15 | 5.136 | 0.3 | 1.772499 / 49.6 | element 8 |
| 16 | -2.284 | 0.09 | 1.84666 / 23.9 | element 9 |
| 17 | -7.559 | 0.75 | air |  |
| 18 | infinity | 0.36 | 1.51633 / 64.1 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0.103774 | -8.83951E-02 | -1.06559E-01 | 1.06695E-01 | -5.49767E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 2.09 | mm | 0.00836 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 2.87 | mm | 0.0115 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
