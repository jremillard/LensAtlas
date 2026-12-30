# Zoom lens, 17 elements, 29.22 to 350.06 mm, f/2.8 to 4.5

- lens: US10761302B2/embodiment-5
- source: US10761302B2
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.22 to 350.06
- f_number: 2.8 to 4.5
- half_field_deg: 32.15 to 3.53
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
17 elements and 5 aspheric surfaces. The focal length is 29.22 to 350.06 mm at f/2.8 to 4.5, with a
half field of 32.15 to 3.53 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d13 | d22 | d25 | d27 | d30 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 29.22 | 2.8 | 32.15 | 2.64 | 117.77 | 40.76 | 4.1 | 39.35 | 8.85 | 22.41013 |
| 2 | 203.97 | 4.36 | 6.05 | 98.22 | 22.2 | 11.52 | 27.29 | 52.78 | 1.46 | 22.461681 |
| 3 | 350.06 | 4.5 | 3.53 | 115.75 | 4.67 | 5.51 | 35.34 | 45.61 | 6.59 | 22.463263 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 305.835 | 4.38 | 1.9165 / 31.6 | element 1 |
| 2 | 136.484 | 21.6 | 1.59522 / 67.7 | element 2 |
| 3 | -5171.068 | 0.46 | air | |
| 4 | 134.374 | 15.89 | 1.59522 / 67.7 | element 3 |
| 5 | 1128.496 | d5 | air | |
| 6 | 145.464 | 2.92 | 1.85135 / 40.1 | element 4 |
| 7 | 46.127 | 14.44 | air | asphere |
| 8 | -88.153 | 2.19 | 1.59522 / 67.7 | element 5 |
| 9 | 58.535 | 7.87 | 1.95906 / 17.5 | element 6 |
| 10 | 173.425 | 7.76 | air | |
| 11 | -54.885 | 2.04 | 1.6968 / 55.5 | element 7 |
| 12 | -111.212 | d12 | air | |
| 13 | infinity | d13 | air | stop |
| 14 | 54.374 | 13.7 | 1.59349 / 67 | element 8, asphere |
| 15 | -272.852 | 14.78 | air | |
| 16 | 271.591 | 2.92 | 1.738 / 32.3 | element 9 |
| 17 | 48.383 | 3.21 | air | |
| 18 | 48.139 | 11.1 | 1.59349 / 67 | element 10, asphere |
| 19 | -221.253 | 2.1 | air | |
| 20 | 98.862 | 10.46 | 1.497 / 81.5 | element 11 |
| 21 | -49.268 | 2.75 | 1.65412 / 39.7 | element 12 |
| 22 | -106.474 | d22 | air | |
| 23 | -818.992 | 6.42 | 1.95906 / 17.5 | element 13, asphere |
| 24 | -87.882 | 2.04 | 1.883 / 40.8 | element 14 |
| 25 | 37.127 | d25 | air | |
| 26 | 131.936 | 8.84 | 1.59522 / 67.7 | element 15 |
| 27 | -257.265 | d27 | air | asphere |
| 28 | 111.434 | 10.75 | 1.59522 / 67.7 | element 16 |
| 29 | -103.993 | 2.17 | 1.85478 / 24.8 | element 17 |
| 30 | -177.79 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | -5.13265E-01 | 8.70559E-07 | 2.82689E-10 | 5.01107E-13 |
| 14 | -6.85397E-01 | -2.98975E-09 | -1.62801E-10 | 3.65985E-14 |
| 18 | 7.55655E-01 | -2.59343E-06 | -3.34100E-10 | -5.60596E-13 |
| 23 | 1.34806E+02 | 4.96620E-07 | -3.04205E-10 | 3.60323E-13 |
| 27 | 6.80445E+00 | -3.77298E-07 | -2.69160E-10 | 8.55024E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.22 | mm | 0.117 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 22.42 | mm | 0.0897 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 203.97 | mm | 0.816 | printed | lens table of Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 22.42 | mm | 0.102 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 350.06 | mm | 1.4 | printed | lens table of Embodiment 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 22.42 | mm | 0.175 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
