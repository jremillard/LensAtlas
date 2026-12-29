# Zoom lens, 7 elements, 21.84 to 55.45 mm, f/5 to 10.09

- lens: US6185050B1/table-4
- source: US6185050B1
- example: Table 4, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 21.84 to 55.45
- f_number: 5 to 10.09
- half_field_deg: 37.51 to 17.14
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Corporation from the patent "Zoom lens having two lens groups". It has 7
elements and 4 aspheric surfaces. The focal length is 21.84 to 55.45 mm at f/5 to 10.09, with a half
field of 37.51 to 17.14 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d13 |
|---|---|---|---|---|---|
| 1 | 21.84 | 5 | 37.51 | 6.2 | 4.66904 |
| 2 | 34.92 | not given | not given | 2.74 | 15.575641 |
| 3 | 55.45 | 10.09 | 17.145 | 0.6 | 32.686995 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.8 | 1.80518 / 25.4 | element 1 |
| 2 | 50.078 | 0.5 | air |  |
| 3 | 35 | 1.2 | 1.497 / 56 | element 2, asphere |
| 4 | 34.558 | 2.22 | air | asphere |
| 5 | -61.877 | 0.7 | 1.834 / 37.2 | element 3 |
| 6 | 50.732 | 1.68 | 1.51633 / 64.1 | element 4 |
| 7 | -10.76 | 2 | air |  |
| 8 | -52.153 | 1.84 | 1.48749 / 70.2 | element 5 |
| 9 | -8.814 | d9 | air |  |
| 10 | 140 | 1.7 | 1.497 / 56 | element 6, asphere |
| 11 | 127 | 5.47 | air | asphere |
| 12 | -7.2 | 0.8 | 1.72916 / 54.7 | element 7 |
| 13 | -31.248 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 3.9677 | -3.315E-04 | -1.4018E-05 | 1.3422E-07 | -8.894E-09 | 0 |
| 4 | 3.7027 | 2.787E-04 | -9.6583E-06 | 4.9653E-07 | -1.9121E-08 | 0 |
| 10 | 368.65 | 1.4133E-05 | 2.264E-06 | -1.1491E-08 | 2.5196E-10 | 2.5109E-11 |
| 11 | -3764.7 | 4.6039E-05 | -1.1532E-05 | 4.5995E-07 | -1.0727E-08 | 1.1714E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 21.84 | mm | 0.0874 | printed | lens table of Table 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 4.68 | mm | 0.0187 | printed | lens table of Table 4 in text.md |
| f_2 | focal length | position 2 | 34.92 | mm | 0.14 | printed | lens table of Table 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 4.68 | mm | 0.0187 | printed | lens table of Table 4 in text.md |
| f_3 | focal length | position 3 | 55.45 | mm | 0.222 | printed | lens table of Table 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 4.68 | mm | 0.0277 | printed | lens table of Table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_2` (calculated 15.5756),
  `bf_3` (calculated 32.687). The patent means something else, or the number was misread.
