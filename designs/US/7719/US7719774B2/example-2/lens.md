# Zoom lens, 9 elements, 6.62 to 44.45 mm, f/3.31 to 5.12

- lens: US7719774B2/example-2
- source: US7719774B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.62 to 44.45
- f_number: 3.31 to 5.12
- half_field_deg: 33.995 to 4.915
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and electronic image pickup
apparatus using the same". It has 9 elements and 7 aspheric surfaces. The focal length is 6.62 to
44.45 mm at f/3.31 to 5.12. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 6.62 | 3.31 | 33.995 | 0.63 | 14.36 | 2.87 | 5.46 |
| 2 | 17.34 | 4.71 | 12.675 | 6.95 | 8.68 | 11.59 | 4.07 |
| 3 | 44.45 | 5.12 | 4.915 | 13.62 | 1.67 | 13.34 | 3.17 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 164.29 | 0.8 | 1.92286 / 18.9 | element 1 |
| 2 | 42.006 | 0.1 | air |  |
| 3 | 20.528 | 3.23 | 1.6935 / 53.21 | element 2 |
| 4 | -36.13 | d4 | air | asphere |
| 5 | -17.43 | 0.8 | 1.83481 / 42.71 | element 3, asphere |
| 6 | 9.847 | 0.89 | air | asphere |
| 7 | 14.81 | 1.96 | 1.92286 / 18.9 | element 4 |
| 8 | -53.551 | 0.45 | air |  |
| 9 | -19.236 | 0.79 | 1.883 / 40.76 | element 5 |
| 10 | 33.352 | d10 | air |  |
| 11 | infinity | 0.14 | air | stop |
| 12 | 4.993 | 2.2 | 1.497 / 81.54 | element 6, asphere |
| 13 | -16.289 | 0.1 | air | asphere |
| 14 | 6.943 | 1.95 | 1.51633 / 64.14 | element 7 |
| 15 | 32.067 | 0.69 | 1.6668 / 33.05 | element 8 |
| 16 | 3.446 | d16 | air |  |
| 17 | 21.059 | 1.95 | 1.6935 / 53.21 | element 9, asphere |
| 18 | -32.749 | d18 | air | asphere |
| 19 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 3.55846E-05 | -7.84781E-08 | 3.91858E-10 | -1.35153E-12 |
| 5 | 0 | 5.3052E-05 | 3.44321E-06 | -2.64614E-09 | -4.17059E-10 |
| 6 | 0 | -2.90084E-04 | 6.88077E-06 | -1.25164E-07 | 4.82695E-09 |
| 12 | 0 | -7.66431E-04 | -1.2622E-05 | -2.78834E-07 | 1.49151E-07 |
| 13 | 0 | 5.71686E-04 | -3.43827E-06 | 8.72738E-07 | 1.92117E-07 |
| 17 | 0 | 3.70848E-04 | -6.6805E-06 | -1.1801E-06 | 3.67358E-08 |
| 18 | 0 | 3.46958E-04 | -1.92683E-05 | -9.42946E-07 | 3.50981E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.62 | mm | 0.0265 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.861 | mm | 0.0274 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 17.34 | mm | 0.0694 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.547 | mm | 0.0222 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 44.45 | mm | 0.178 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.623 | mm | 0.029 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 6.92487),
  `bf_3` (calculated 4.64531). The patent means something else, or the number was misread.
