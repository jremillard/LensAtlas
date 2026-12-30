# Zoom lens, 9 elements, 4.33 to 17.19 mm, f/2.56 to 6.14

- lens: US7675688B2/table-3
- source: US7675688B2
- example: Table 3, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.33 to 17.19
- f_number: 2.56 to 6.14
- half_field_deg: 43.28
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system, optical device with zoom lens
system, and method of manufacturing zoom lens system". It has 9 elements and 2 aspheric surfaces.
The focal length is 4.33 to 17.19 mm at f/2.56 to 6.14, with a half field of 43.28 degrees. The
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
| 1 | 4.33 | 2.56 | 43.28 | 12.6475 | 4.4871 | 1.263164 |
| 2 | 8.6 | not given | 21.64 | 4.5853 | 10.2014 | 1.262811 |
| 3 | 17.19 | 6.14 | 43.28 | 0.5 | 21.6969 | 1.261519 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.4213 | 1 | 1.80139 / 45.46 | element 1 |
| 2 | 4.3737 | 4 | air | asphere |
| 3 | -49.4891 | 0.7 | 1.48749 / 70.45 | element 2 |
| 4 | 23.3035 | 0.1 | air |  |
| 5 | 11.7857 | 1.65 | 1.84666 / 23.78 | element 3 |
| 6 | 40.9541 | d6 | air |  |
| 7 | 5.8535 | 1.55 | 1.80139 / 45.46 | element 4, asphere |
| 8 | 57.7049 | 0.6 | air |  |
| 9 | infinity | -0.4 | air | stop |
| 10 | 6.5753 | 1.7 | 1.713 / 53.89 | element 5 |
| 11 | -342.8658 | 0.4 | 2.0033 / 28.27 | element 6 |
| 12 | 4.1106 | 0.4 | air |  |
| 13 | 6.8134 | 0.4 | 1.883 / 40.77 | element 7 |
| 14 | 3.5914 | 1.7 | 1.51823 / 58.89 | element 8 |
| 15 | -17.6104 | d15 | air |  |
| 16 | 16.3327 | 1.6 | 1.603 / 65.47 | element 9 |
| 17 | -56.6611 | 1.2188 | air |  |
| 18 | infinity | 0.25 | 1.5168 / 64.12 |  |
| 19 | infinity | 0.5 | air |  |
| 20 | infinity | 0.5 | 1.5168 / 64.12 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.8303 | 3.7109E-04 | 1.0258E-05 | -1.196E-07 | 5.0896E-09 |
| 7 | -0.5382 | 2.392E-05 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.33 | mm | 0.0173 | printed | lens table of Table 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.2635 | mm | 0.006 | printed | lens table of Table 3 in text.md |
| ih_1 | image height of the chief ray, magnitude | 43.28 deg, position 1 | 3.9 | mm | 0.078 | printed | lens table of Table 3 in text.md |
| f_2 | focal length | position 2 | 8.6 | mm | 0.051 | printed | lens table of Table 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.2635 | mm | 0.006 | printed | lens table of Table 3 in text.md |
| f_3 | focal length | position 3 | 17.19 | mm | 0.0688 | printed | lens table of Table 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.2635 | mm | 0.0086 | printed | lens table of Table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
