# Zoom lens, 9 elements, 4.33 to 17.19 mm, f/2.62 to 6.24

- lens: US7675688B2/table-1
- source: US7675688B2
- example: Table 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.33 to 17.19
- f_number: 2.62 to 6.24
- half_field_deg: 43.24
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system, optical device with zoom lens
system, and method of manufacturing zoom lens system". It has 9 elements and 2 aspheric surfaces.
The focal length is 4.33 to 17.19 mm at f/2.62 to 6.24, with a half field of 43.24 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d15 | d21 |
|---|---|---|---|---|---|---|
| 1 | 4.33 | 2.62 | 43.24 | 13.5732 | 4.1073 | 0.524052 |
| 2 | 8.6 | not given | 21.62 | 4.8967 | 9.1468 | 0.523942 |
| 3 | 17.19 | 6.24 | 43.24 | 0.5 | 19.2847 | 0.523845 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.7601 | 1 | 1.864 / 40.58 | element 1 |
| 2 | 4.7303 | 4.05 | air | asphere |
| 3 | -42.403 | 0.7 | 1.603 / 65.47 | element 2 |
| 4 | 31 | 0.1 | air |  |
| 5 | 13.1113 | 1.65 | 1.84666 / 23.78 | element 3 |
| 6 | 83.9806 | d6 | air |  |
| 7 | 6.1158 | 1.5 | 1.80139 / 45.46 | element 4, asphere |
| 8 | 314.7297 | 0.6 | air |  |
| 9 | infinity | -0.5 | air | stop |
| 10 | 5.3018 | 1.8 | 1.713 / 53.89 | element 5 |
| 11 | -129.8364 | 0.4 | 2.0033 / 28.27 | element 6 |
| 12 | 3.6195 | 0.45 | air |  |
| 13 | 7.5387 | 0.4 | 1.883 / 40.77 | element 7 |
| 14 | 3.4988 | 1.65 | 1.51823 / 58.89 | element 8 |
| 15 | -25.0532 | d15 | air |  |
| 16 | 19.3224 | 1.65 | 1.603 / 65.47 | element 9 |
| 17 | -29.0728 | 1.3736 | air |  |
| 18 | infinity | 0.25 | 1.5168 / 64.12 |  |
| 19 | infinity | 0.5 | air |  |
| 20 | infinity | 0.5 | 1.5168 / 64.12 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.8634 | 4.1557E-04 | 8.7782E-06 | -7.9464E-08 | 3.9377E-09 |
| 7 | -0.5382 | 2.392E-05 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.33 | mm | 0.0173 | printed | lens table of Table 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5242 | mm | 0.006 | printed | lens table of Table 1 in text.md |
| ih_1 | image height of the chief ray, magnitude | 43.24 deg, position 1 | 3.9 | mm | 0.078 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 8.6 | mm | 0.051 | printed | lens table of Table 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5242 | mm | 0.006 | printed | lens table of Table 1 in text.md |
| f_3 | focal length | position 3 | 17.19 | mm | 0.0688 | printed | lens table of Table 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5242 | mm | 0.0086 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
