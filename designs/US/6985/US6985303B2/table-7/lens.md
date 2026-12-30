# Zoom lens, 18 elements, 4.46 to 61.54 mm, f/1.66

- lens: US6985303B2/table-7
- source: US6985303B2
- example: Table 7, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.46 to 61.54
- f_number: 1.66
- half_field_deg: 35.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujinon Corporation from the patent "Rear focus zoom lens". It has 18 elements and
one aspheric surface. The focal length is 4.46 to 61.54 mm at f/1.66, with a half field of 35.7
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d13 | d19 | d35 |
|---|---|---|---|---|---|---|---|
| 1 | 4.46 | 1.66 | 35.7 | 0.82 | 56.54 | 2.2 | 8.198564 |
| 2 | 17.84 | 1.66 | not given | 22.31 | 27.97 | 9.27 | 8.201135 |
| 3 | 61.54 | 1.66 | not given | 31.2 | 8.84 | 19.51 | 8.200321 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 328.12 | 1.8 | 1.8466 / 23.9 | element 1 |
| 2 | 45.56 | 4.18 | air |  |
| 3 | 99.75 | 6.53 | 1.603 / 65.4 | element 2 |
| 4 | -99.75 | 0.1 | air |  |
| 5 | 39.3 | 7.19 | 1.7725 / 49.6 | element 3 |
| 6 | -592.56 | d6 | air |  |
| 7 | 67.41 | 0.8 | 1.8348 / 42.7 | element 4 |
| 8 | 15.63 | 2.57 | air |  |
| 9 | -88.1 | 0.8 | 1.8348 / 42.7 | element 5 |
| 10 | 45.87 | 2.01 | air |  |
| 11 | -20.65 | 0.8 | 1.8348 / 42.7 | element 6 |
| 12 | 11.33 | 5.29 | 1.80517 / 25.4 | element 7 |
| 13 | -62.17 | d13 | air |  |
| 14 | infinity | 2.1 | air | stop |
| 15 | -65.43 | 6.52 | 1.71299 / 53.8 | element 8 |
| 16 | -13.16 | 1.04 | 1.8466 / 23.9 | element 9 |
| 17 | -23.7 | 0.1 | air |  |
| 18 | 42.13 | 2.92 | 1.816 / 46.6 | element 10 |
| 19 | -137.95 | d19 | air |  |
| 20 | -33.1 | 0.81 | 1.804 / 46.6 | element 11 |
| 21 | 11.38 | 5.69 | 1.8466 / 23.9 | element 12 |
| 22 | 85.98 | 8.37 | air |  |
| 23 | -70.57 | 2.73 | 1.8348 / 42.7 | element 13 |
| 24 | 70.57 | 1.06 | air |  |
| 25 | 23.83 | 1.02 | 1.8348 / 42.7 | element 14 |
| 26 | 12.97 | 7.92 | 1.56732 / 42.8 | element 15 |
| 27 | -42.96 | 0.5 | air |  |
| 28 | 57.15 | 1 | 1.8466 / 23.9 | element 16 |
| 29 | 13.26 | 6.02 | 1.62041 / 60.3 | element 17 |
| 30 | -58.36 | 0.1 | air |  |
| 31 | 137.67 | 3.57 | 1.497 / 81.3 | element 18, asphere |
| 32 | -26.33 | 0 | air |  |
| 33 | infinity | 21 | 1.70154 / 41.1 |  |
| 34 | infinity | 6.75 | 1.51633 / 64 |  |
| 35 | infinity | d35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 31 | 0 | -2.1283E-06 | 1.412E-07 | -2.0977E-10 | 9.549E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.46 | mm | 0.0178 | printed | lens table of Table 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.24 | mm | 0.033 | printed | lens table of Table 7 in text.md |
| f_2 | focal length | position 2 | 17.84 | mm | 0.0714 | printed | lens table of Table 7 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 8.24 | mm | 0.033 | printed | lens table of Table 7 in text.md |
| f_3 | focal length | position 3 | 61.54 | mm | 0.246 | printed | lens table of Table 7 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 8.24 | mm | 0.033 | printed | lens table of Table 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 8.19856),
  `bf_2` (calculated 8.20114), `bf_3` (calculated 8.20032). The patent means something else, or the
  number was misread.
