# Zoom lens, 7 elements, 7.73 to 19.65 mm, f/2.7

- lens: US5315438A/example-11
- source: US5315438A
- example: Example 11, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.73 to 19.65
- f_number: 2.7
- half_field_deg: 22.2 to 8.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 7 elements and 3
aspheric surfaces. The focal length is 7.73 to 19.65 mm at f/2.7, with a half field of 22.2 to 8.8
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d6 | d8 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 7.73 | 2.7 | 22.2 | 0.763 | 0.973 | 9.264 | 0.9998182 |
| 2 | 12.3 | 2.7 | 14.3 | 5.477 | 1.915 | 3.608 | 0.9998137 |
| 3 | 19.65 | 2.7 | 8.8 | 9.277 | 0.973 | 0.75 | 0.9997836 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.7946 | 1.4097 | 1.84666 / 23.78 | element 1 |
| 2 | 11.653 | 0.1743 | air |  |
| 3 | 11.8216 | 3.4004 | 1.6968 / 56.49 | element 2 |
| 4 | -245.1207 | d4 | air |  |
| 5 | -22.2084 | 1 | 1.6968 / 56.49 | element 3 |
| 6 | 5.8519 | d6 | air | asphere |
| 7 | 7.5964 | 1.4 | 1.84666 / 23.78 | element 4 |
| 8 | 11.0167 | d8 | air |  |
| 9 | infinity | 0.8 | air | stop |
| 10 | 4.5276 | 2.3284 | 1.72 / 50.25 | element 5, asphere |
| 11 | 45.3703 | 1.2323 | air |  |
| 12 | 24.9582 | 0.8 | 1.80518 / 25.43 | element 6 |
| 13 | 3.6293 | 1.04 | air |  |
| 14 | 4.5482 | 2.1063 | 1.6935 / 53.23 | element 7 |
| 15 | 115.0989 | 1.9839 | air | asphere |
| 16 | infinity | 1.2 | 1.51633 / 64.15 |  |
| 17 | infinity | 3.3 | 1.54771 / 62.83 |  |
| 18 | infinity | 0.375 | air |  |
| 19 | infinity | 0.45 | 1.51633 / 64.15 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | -2.3998E-04 | -2.9906E-05 | 4.1548E-07 |
| 10 | 0 | -7.6945E-04 | 5.9072E-05 | -1.1708E-05 |
| 15 | 0 | 1.4822E-03 | 2.0025E-04 | -1.2005E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.73 | mm | 0.0309 | printed | lens table of Example 11 in text.md |
| f_2 | focal length | position 2 | 12.3 | mm | 0.051 | printed | lens table of Example 11 in text.md |
| f_3 | focal length | position 3 | 19.65 | mm | 0.0786 | printed | lens table of Example 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 12.4534). The
  printed focal length of the middle position is probably rounded or nominal.
