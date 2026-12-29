# Zoom lens, 13 elements, 36.023 to 103.01 mm, f/3.6 to 4.6

- lens: US5032013A/table-1
- source: US5032013A
- example: Table 1, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 6
- object: infinity
- focal_length_mm: 36.023 to 103.01
- f_number: 3.6 to 4.6
- half_field_deg: 32.35 to 11.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 13 elements and one aspheric
surface. The focal length is 36.023 to 103.01 mm at f/3.6 to 4.6, with a half field of 32.35 to 11.4
degrees. The table gives 6 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d12 | d17 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 36.023 | 3.6 | 32.35 | 1.7742 | 14.484 | 9.1067 | 41.41761 |
| 2 | 50 | not given | not given | 8.858 | 10.4575 | 8.2271 | 47.74756 |
| 3 | 60.0215 | not given | not given | 12.6201 | 8.3965 | 7.7378 | 51.26924 |
| 4 | 70 | not given | not given | 15.755 | 6.7194 | 7.5315 | 54.04888 |
| 5 | 85 | not given | not given | 19.6173 | 4.5965 | 7.3166 | 57.21668 |
| 6 | 103.01 | 4.6 | 11.4 | 23.3295 | 2.3855 | 7.3778 | 59.77599 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 118.343 | 1.5 | 1.86074 / 23 | element 1 |
| 2 | 58.652 | 7.3 | 1.5186 / 69.9 | element 2 |
| 3 | -122.366 | 0.1 | air |  |
| 4 | 33.396 | 3.8 | 1.6968 / 55.6 | element 3 |
| 5 | 52.876 | d5 | air |  |
| 6 | 75.599 | 1.5 | 1.6968 / 55.6 | element 4, asphere |
| 7 | 12.95 | 5.1 | air |  |
| 8 | -23.991 | 1.2 | 1.6968 / 55.6 | element 5 |
| 9 | 119.072 | 0.2 | air |  |
| 10 | 29.764 | 3.3 | 1.80458 / 25.5 | element 6 |
| 11 | -72.192 | 1.2 | 1.84042 / 43.3 | element 7 |
| 12 | 176.707 | d12 | air |  |
| 13 | 47.033 | 3.5 | 1.5168 / 64.1 | element 8 |
| 14 | -38.87 | 0.1 | air |  |
| 15 | 20.876 | 6.2 | 1.50137 / 56.4 | element 9 |
| 16 | -21.57 | 3 | 1.80384 / 33.9 | element 10 |
| 17 | 59.932 | d17 | air |  |
| 18 | 356.27 | 4.5 | 1.6172 / 54 | element 11 |
| 19 | -22.902 | 0.1 | air |  |
| 20 | 78.513 | 3.3 | 1.6516 / 58.5 | element 12 |
| 21 | -56.099 | 2.4 | air |  |
| 22 | -19.489 | 1.2 | 1.79631 / 40.9 | element 13 |
| 23 | -387.662 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -1.914E-06 | -9.12E-08 | 7.857E-10 | -3.257E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.023 | mm | 0.144 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Table 1 in text.md |
| f_3 | focal length | position 3 | 60.0215 | mm | 0.24 | printed | lens table of Table 1 in text.md |
| f_4 | focal length | position 4 | 70 | mm | 0.28 | printed | lens table of Table 1 in text.md |
| f_5 | focal length | position 5 | 85 | mm | 0.34 | printed | lens table of Table 1 in text.md |
| f_6 | focal length | position 6 | 103.01 | mm | 0.412 | printed | lens table of Table 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 41.4165 | mm | 0.166 | printed | lens table of Table 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 47.7463 | mm | 0.191 | printed | lens table of Table 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 51.268 | mm | 0.205 | printed | lens table of Table 1 in text.md |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 54.0476 | mm | 0.216 | printed | lens table of Table 1 in text.md |
| bf_5 | paraxial focus from the last surface of the table | position 5 | 57.2155 | mm | 0.229 | printed | lens table of Table 1 in text.md |
| bf_6 | paraxial focus from the last surface of the table | position 6 | 59.7749 | mm | 0.239 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
