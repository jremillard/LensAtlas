# Zoom lens, 13 elements, 3.95 to 117.99 mm, f/2.77 to 5.76

- lens: US8184377B2/embodiment-2
- source: US8184377B2
- example: Numerical Embodiment 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 3.95 to 117.99
- f_number: 2.77 to 5.76
- half_field_deg: 44.9 to 1.86
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 13 elements and 4 aspheric surfaces. The focal length is 3.95 to 117.99
mm at f/2.77 to 5.76, with a half field of 44.9 to 1.86 degrees. The table gives 4 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d14 | d20 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 3.95 | 2.77 | 44.9 | 0.78 | 30.98 | 11.13 | 1.9 | 2.69 | 6.88 |
| 2 | 7.34 | 3.34 | 28.2 | 6.46 | 16.87 | 8.04 | 1.91 | 5.91 | 8.79 |
| 3 | 21.44 | 4.34 | 10.1 | 25.81 | 5.76 | 5.6 | 1.93 | 8.63 | 16.03 |
| 4 | 117.99 | 5.76 | 1.86 | 50.32 | 1.57 | 1.32 | 1.96 | 24.05 | 10 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.2 | 1.6 | 1.8 / 29.8 | element 1 |
| 2 | 41.164 | 6.05 | 1.497 / 81.5 | element 2 |
| 3 | 1981.992 | 0.18 | air |  |
| 4 | 42.972 | 3.38 | 1.713 / 53.9 | element 3 |
| 5 | 163.523 | d5 | air |  |
| 6 | 120.14 | 1 | 1.804 / 46.6 | element 4 |
| 7 | 8.988 | 3.38 | air |  |
| 8 | 21.988 | 0.8 | 1.8596 / 40.4 | element 5 |
| 9 | 11.179 | 2.96 | air | asphere |
| 10 | -121.625 | 0.7 | 1.816 / 46.6 | element 6 |
| 11 | 30.103 | 0.3 | air |  |
| 12 | 16.537 | 2.12 | 1.92286 / 18.9 | element 7 |
| 13 | 73.84 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 7.856 | 2.62 | 1.58313 / 59.4 | element 8, asphere |
| 16 | 21.34 | 3.07 | air | asphere |
| 17 | 17.051 | 0.7 | 1.80518 / 25.4 | element 9 |
| 18 | 8.004 | 0.32 | air |  |
| 19 | 9.507 | 2.79 | 1.48749 / 70.2 | element 10 |
| 20 | -9.954 | d20 | air |  |
| 21 | -7.647 | 0.7 | 1.7725 / 49.6 | element 11 |
| 22 | -16.822 | d22 | air |  |
| 23 | 28.147 | 1.7 | 1.48749 / 70.2 | element 12 |
| 24 | -96.067 | d24 | air |  |
| 25 | 68.321 | 1 | 1.55332 / 71.7 | element 13, asphere |
| 26 | 153.178 | 1 | air |  |
| 27 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 28 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 9 | -0.845926 | 3.70989E-05 | -1.14391E-07 | 0 |
| 15 | 0.0723287 | -1.1209E-04 | -1.00884E-06 | -3.88181E-08 |
| 16 | -10.0023 | 2.35114E-04 | 0 | 0 |
| 25 | -48.2923 | -1.50317E-04 | 2.85996E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.95 | mm | 0.0158 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 2.03 | mm | 0.00812 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 44.9 deg, position 1 | 3.49 | mm | 0.0698 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 7.34 | mm | 0.0294 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 2.03 | mm | 0.00812 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 21.44 | mm | 0.0858 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 2.03 | mm | 0.0107 | printed | TABLE-US-00002 or the text next to it |
| f_4 | focal length | position 4 | 117.99 | mm | 0.472 | printed | TABLE-US-00002 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 2.03 | mm | 0.059 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf_2` (calculated 2.04184): one BF (2.03) printed for all positions; the table
  gives 2.042.
- **Doubtful value** `bf_3` (calculated 2.01871): one BF printed for all positions; the table gives
  2.019.
