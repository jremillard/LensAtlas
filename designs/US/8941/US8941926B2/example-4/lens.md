# Zoom lens, 13 elements, 4.01 to 46.53 mm, f/1.83 to 2.82

- lens: US8941926B2/example-4
- source: US8941926B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.01 to 46.53
- f_number: 1.83 to 2.82
- half_field_deg: 38.21 to 3.58
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens, image pickup apparatus using the
same, image transmission apparatus, and image transmission system". It has 13 elements and 6
aspheric surfaces. The focal length is 4.01 to 46.53 mm at f/1.83 to 2.82, with a half field of
38.21 to 3.58 degrees. The table gives 3 positions.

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
| 1 | 4.01 | 1.83 | 38.21 | 1 | 5.2 | 28.61 | 16.08 | 2.96 |
| 2 | 8.94 | 2.02 | 18.235 | 15 | 2.1 | 17.61 | 12.01 | 6.33 |
| 3 | 46.53 | 2.82 | 3.58 | 31.01 | 2.1 | 1.6 | 4.74 | 13.6 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.633 | 1.1 | 1.84666 / 23.78 | element 1 |
| 2 | 34.422 | 9.5 | 1.48749 / 70.23 | element 2 |
| 3 | 624.118 | 0.15 | air |  |
| 4 | 33.573 | 5.4 | 1.72916 / 54.68 | element 3 |
| 5 | 102.157 | d5 | air |  |
| 6 | 315.891 | 1.1 | 1.72916 / 54.68 | element 4 |
| 7 | 7.39 | 4.29 | air |  |
| 8 | 51.959 | 1.1 | 1.53368 / 55.87 | element 5, asphere |
| 9 | 18.046 | d9 | air | asphere |
| 10 | -15.144 | 0.85 | 1.618 / 63.4 | element 6 |
| 11 | 213.826 | 2.2 | 1.94595 / 17.98 | element 7 |
| 12 | -29.905 | d12 | air |  |
| 13 | infinity | 0.7 | air | stop |
| 14 | 12.96 | 3.2 | 1.53368 / 55.87 | element 8, asphere |
| 15 | -19.806 | 0.15 | air | asphere |
| 16 | 84.844 | 0.7 | 1.84666 / 23.78 | element 9 |
| 17 | 17.814 | d17 | air |  |
| 18 | 20.32 | 3.4 | 1.72342 / 37.95 | element 10 |
| 19 | -33.647 | 0.15 | air |  |
| 20 | 16.079 | 3.8 | 1.58313 / 59.38 | element 11 |
| 21 | -16.079 | 0.7 | 1.80518 / 25.42 | element 12 |
| 22 | 15.753 | d22 | air |  |
| 23 | -92.156 | 1.6 | 1.53368 / 55.87 | element 13, asphere |
| 24 | -14.108 | 2.7 | air | asphere |
| 25 | infinity | 1 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.3 | air |  |
| 27 | infinity | 0.7 | 1.51633 / 64.14 |  |
| 28 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | -4.919536E-04 | 6.790006E-06 | -1.280006E-08 | -6.610006E-10 |
| 9 | 0 | -7.09915E-04 | 7.88E-06 | -6.18E-08 | -6.52E-10 |
| 14 | 0 | -9.18E-05 | 1.69E-09 | 0 | 0 |
| 15 | 0 | 7.15E-05 | 0 | 0 | 0 |
| 23 | 0 | -4.80905E-04 | 1.19E-05 | 4.62E-08 | 0 |
| 24 | 0 | -2.15E-05 | 1.2E-05 | 6.33E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.01 | mm | 0.016 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.61 | mm | 0.0184 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 8.94 | mm | 0.0358 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.66 | mm | 0.0186 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 46.53 | mm | 0.186 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.69 | mm | 0.0233 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
