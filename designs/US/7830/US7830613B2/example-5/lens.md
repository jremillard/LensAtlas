# Zoom lens, 9 elements, 5.06 to 34.09 mm, f/3.14 to 6.04

- lens: US7830613B2/example-5
- source: US7830613B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.06 to 34.09
- f_number: 3.14 to 6.04
- half_field_deg: 40.76 to 6.28
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and an imaging apparatus
incorporating the same". It has 9 elements and 7 aspheric surfaces. The focal length is 5.06 to
34.09 mm at f/3.14 to 6.04, with a half field of 40.76 to 6.28 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 5.06 | 3.14 | 40.755 | 0.25 | 11.22 | 5.53 | 1.96 |
| 2 | 12.86 | 4.03 | 16.43 | 6.34 | 3.94 | 6.01 | 5.69 |
| 3 | 34.09 | 6.04 | 6.275 | 11.7 | 0.7 | 16.9 | 4.59 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.912 | 0.8 | 1.84666 / 23.78 | element 1 |
| 2 | 12.037 | 2.98 | 1.7725 / 49.6 | element 2 |
| 3 | 85.075 | d3 | air |  |
| 4 | 52.269 | 0.75 | 1.883 / 40.76 | element 3 |
| 5 | 4.5 | 2.41 | air |  |
| 6 | -30.82 | 0.6 | 1.58313 / 59.38 | element 4, asphere |
| 7 | 14.57 | 0.1 | air | asphere |
| 8 | 10.821 | 1.24 | 1.94595 / 17.98 | element 5 |
| 9 | 42.997 | d9 | air |  |
| 10 | infinity | -0.3 | air | stop |
| 11 | 4.174 | 1.89 | 1.497 / 81.61 | element 6, asphere |
| 12 | -12.814 | 0.1 | air | asphere |
| 13 | 6.462 | 1.35 | 2.10225 / 16.8 | element 7 |
| 14 | 3.994 | d14 | air | asphere |
| 15 | 15 | 1.48 | 1.52542 / 55.78 | element 8, asphere |
| 16 | -60.061 | d16 | air | asphere |
| 17 | -15 | 0.8 | 1.52542 / 55.78 | element 9 |
| 18 | -14.474 | 0.1 | air |  |
| 19 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 7.548 | -7.20453E-04 | 4.6025E-06 | 0 |
| 7 | -19.224 | -3.45511E-04 | -1.38155E-05 | 0 |
| 11 | -0.986 | 7.82686E-04 | -9.1623E-05 | 0 |
| 12 | -4.094 | 1.33854E-04 | -1.75238E-04 | 1.11412E-05 |
| 14 | -0.696 | 2.85239E-03 | 2.68798E-04 | 0 |
| 15 | 0 | 4.2297E-05 | -4.51175E-06 | 0 |
| 16 | 0 | -5.7322E-04 | 2.6052E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.06 | mm | 0.0202 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 1.63 | mm | 0.00652 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.755 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 12.86 | mm | 0.0514 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 1.63 | mm | 0.00652 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 34.09 | mm | 0.136 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 1.63 | mm | 0.017 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `ih_1`
  (calculated 3.74618). The patent means something else, or the number was misread.
