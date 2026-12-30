# Zoom lens, 13 elements, 3.93 to 45.19 mm, f/1.83 to 2.98

- lens: US8941926B2/example-5
- source: US8941926B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.93 to 45.19
- f_number: 1.83 to 2.98
- half_field_deg: 38.91 to 3.665
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens, image pickup apparatus using the
same, image transmission apparatus, and image transmission system". It has 13 elements and 6
aspheric surfaces. The focal length is 3.93 to 45.19 mm at f/1.83 to 2.98. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 13 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d9 | d12 | d17 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.93 | 1.83 | 38.91 | 0.9 | 9.3 | 24.52 | 16.59 | 2.79 |
| 2 | 9.49 | 2.08 | 17.09 | 15.9 | 2.1 | 16.72 | 12.91 | 6.47 |
| 3 | 45.19 | 2.98 | 3.665 | 30.77 | 2.1 | 1.85 | 5.39 | 13.99 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.71 | 2 | 1.84666 / 23.78 | element 1 |
| 2 | 34.286 | 9.6 | 1.48749 / 70.24 | element 2 |
| 3 | 583.367 | 0.15 | air |  |
| 4 | 34.952 | 5.4 | 1.72916 / 54.68 | element 3 |
| 5 | 119.01 | d5 | air |  |
| 6 | -699.8 | 1.1 | 1.72916 / 54.68 | element 4 |
| 7 | 7.469 | 4.03 | air |  |
| 8 | 53.197 | 1.1 | 1.53368 / 55.9 | element 5, asphere |
| 9 | 19.372 | d9 | air | asphere |
| 10 | -16.251 | 0.85 | 1.618 / 63.4 | element 6 |
| 11 | 154.322 | 2.2 | 1.94595 / 17.98 | element 7 |
| 12 | -34.424 | d12 | air |  |
| 13 | infinity | 0.7 | air | stop |
| 14 | 13.039 | 3.2 | 1.53368 / 55.9 | element 8, asphere |
| 15 | -19.646 | 0.15 | air | asphere |
| 16 | 66.047 | 0.7 | 1.84666 / 23.78 | element 9 |
| 17 | 17.232 | d17 | air |  |
| 18 | 20.705 | 3.4 | 1.713 / 53.87 | element 10 |
| 19 | -33.033 | 0.15 | air |  |
| 20 | 16.182 | 3.8 | 1.59551 / 39.24 | element 11 |
| 21 | -16.182 | 0.7 | 1.80518 / 25.43 | element 12 |
| 22 | 15.696 | d22 | air |  |
| 23 | -79.083 | 1.6 | 1.53368 / 55.9 | element 13, asphere |
| 24 | -13.627 | 2.7 | air | asphere |
| 25 | infinity | 1 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.3 | air |  |
| 27 | infinity | 0.7 | 1.51633 / 64.14 |  |
| 28 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | -5.03E-04 | 7.4458E-06 | -2.4157E-08 | -1.9834E-10 |
| 9 | 0 | -7.1705E-04 | 7.9844E-06 | -4.396E-08 | -7.9512E-10 |
| 14 | 0 | -9.56E-05 | 2.3812E-08 | 0 | 0 |
| 15 | 0 | 6.97E-05 | 0 | 0 | 0 |
| 23 | 0 | -5.3536E-04 | 1.443E-05 | 9.6017E-08 | 0 |
| 24 | 0 | -3.187E-05 | 1.0162E-05 | 3.2608E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.93 | mm | 0.0157 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.61 | mm | 0.0184 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 9.49 | mm | 0.038 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.63 | mm | 0.0185 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 45.19 | mm | 0.181 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.61 | mm | 0.0226 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
