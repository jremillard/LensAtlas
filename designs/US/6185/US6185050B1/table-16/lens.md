# Zoom lens, 7 elements, 21.85 to 55.91 mm, f/5.1 to 10.1

- lens: US6185050B1/table-16
- source: US6185050B1
- example: Table 16, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 21.85 to 55.91
- f_number: 5.1 to 10.1
- half_field_deg: 37.59 to 17.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Corporation from the patent "Zoom lens having two lens groups". It has 7
elements and 4 aspheric surfaces. The focal length is 21.85 to 55.91 mm at f/5.1 to 10.1, with a
half field of 37.59 to 17.15 degrees. The table gives 3 positions.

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
| 1 | 21.85 | 5.1 | 37.585 | 9.35 | 3.87783 |
| 2 | 33.65 | not given | not given | 5.35 | 14.259144 |
| 3 | 55.91 | 10.1 | 17.15 | 2.4 | 33.816888 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.8 | 1.84666 / 23.8 | element 1 |
| 2 | 58.277 | 0.5 | air |  |
| 3 | 35 | 1.2 | 1.583 / 30 | element 2, asphere |
| 4 | 34.558 | 2.57 | air | asphere |
| 5 | -24.873 | 0.6 | 1.7859 / 44.2 | element 3 |
| 6 | 14.45 | 2.15 | 1.54072 / 47.2 | element 4 |
| 7 | -14.474 | 0.2 | air |  |
| 8 | 30.39 | 2.48 | 1.48749 / 70.2 | element 5 |
| 9 | -8.906 | d9 | air |  |
| 10 | 85 | 1.7 | 1.583 / 30 | element 6, asphere |
| 11 | 84.25 | 5.7 | air | asphere |
| 12 | -7.789 | 0.8 | 1.7725 / 49.6 | element 7 |
| 13 | -25.813 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 9.7759 | -2.9015E-04 | -3.0505E-06 | 4.9592E-08 | -3.3698E-09 | 0 |
| 4 | -4.461 | 3.0442E-04 | 4.0461E-06 | 4.1349E-08 | 1.9857E-09 | 0 |
| 10 | 145.79 | 7.5964E-05 | 8.4054E-06 | -3.9384E-07 | 1.0418E-08 | -9.1007E-11 |
| 11 | -5.1166 | 9.9228E-06 | 6.2748E-06 | -2.075E-07 | 3.5904E-09 | -3.0505E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 21.85 | mm | 0.0874 | printed | lens table of Table 16 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 3.9 | mm | 0.051 | printed | lens table of Table 16 in text.md |
| f_2 | focal length | position 2 | 33.65 | mm | 0.135 | printed | lens table of Table 16 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 3.9 | mm | 0.051 | printed | lens table of Table 16 in text.md |
| f_3 | focal length | position 3 | 55.91 | mm | 0.224 | printed | lens table of Table 16 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 3.9 | mm | 0.051 | printed | lens table of Table 16 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_2` (calculated 14.2591),
  `bf_3` (calculated 33.8169). The patent means something else, or the number was misread.
