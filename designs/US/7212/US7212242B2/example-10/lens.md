# Zoom lens, 4 elements, 4.38 to 12.7 mm, f/2.84 to 4.4

- lens: US7212242B2/example-10
- source: US7212242B2
- example: Example 10, in text.md
- type: zoom lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.38 to 12.7
- f_number: 2.84 to 4.4
- half_field_deg: 37.2 to 14.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Electronic image pickup system". It has 4
elements and 8 aspheric surfaces. The focal length is 4.38 to 12.7 mm at f/2.84 to 4.4, with a half
field of 37.2 to 14.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d9 |
|---|---|---|---|---|---|
| 1 | 4.38 | 2.84 | 37.2 | 19.85 | 6.61 |
| 2 | 7.516 | 3.42 | 24 | 8.42 | 9.22 |
| 3 | 12.7 | 4.4 | 14.7 | 1.91 | 13.52 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -31.474 | 1.2 | 1.883 / 40.76 | element 1, asphere |
| 2 | 6.197 | 2.48 | air | asphere |
| 3 | 10.479 | 2.2 | 1.84666 / 23.78 | element 2, asphere |
| 4 | 47.491 | d4 | air | asphere |
| 5 | infinity | 0.8 | air | stop |
| 6 | 3.789 | 3.61 | 1.497 / 81.54 | element 3, asphere |
| 7 | -16.623 | 0 | air | asphere |
| 8 | -39.726 | 0.8 | 1.84666 / 23.78 | element 4, asphere |
| 9 | 14.332 | d9 | air | asphere |
| 10 | infinity | 1.44 | 1.54771 / 62.84 |  |
| 11 | infinity | 0.8 | air |  |
| 12 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 13 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 9.59521E-04 | -1.72098E-05 | 1.13583E-07 |
| 2 | 0 | -3.60488E-04 | 3.77368E-05 | -1.07135E-06 |
| 3 | 0 | -1.01828E-03 | 1.27783E-05 | 1.61699E-07 |
| 4 | 0 | -5.6777E-04 | 1.51253E-06 | 1.26398E-07 |
| 6 | 0 | -8.01515E-04 | -2.76063E-05 | -3.86277E-06 |
| 7 | 0 | 9.05298E-03 | -1.86656E-03 | 1.48924E-04 |
| 8 | 0 | 9.67002E-03 | -1.17161E-03 | 7.64468E-05 |
| 9 | 0 | 7.85242E-03 | 1.15922E-04 | 3.78215E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.38 | mm | 0.0175 | printed | lens table of Example 10 in text.md |
| f_2 | focal length | position 2 | 7.516 | mm | 0.0301 | printed | lens table of Example 10 in text.md |
| f_3 | focal length | position 3 | 12.7 | mm | 0.051 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
