# Zoom lens, 11 elements, 15.43 to 59 mm, f/2.88 to 5.94

- lens: US8976228B2/example-2
- source: US8976228B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.43 to 59
- f_number: 2.88 to 5.94
- half_field_deg: 33.82 to 11.26
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 11 elements and 5 aspheric surfaces. The focal length is 15.43 to 59 mm at f/2.88
to 5.94, with a half field of 33.82 to 11.26 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 20.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d12 | d20 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 15.43 | 2.88 | 33.82 | 0.95 | 20.14 | 0.5 | 10.5 | 6.77 |
| 2 | 29.2 | 4.57 | 21.61 | 5.27 | 9.22 | 2.4 | 21.44 | 4.92 |
| 3 | 59 | 5.94 | 11.26 | 15.95 | 1.2 | 0.03 | 36.52 | 5.22 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 194.535 | 1.7 | 1.84666 / 23.9 | element 1 |
| 2 | 67.437 | 0.47 | air |  |
| 3 | 84.543 | 2.3 | 1.7725 / 49.6 | element 2 |
| 4 | 942.123 | 0.15 | air |  |
| 5 | 43.809 | 2.8 | 1.7725 / 49.6 | element 3 |
| 6 | 270.3 | d6 | air |  |
| 7 | 803.525 | 1.3 | 1.85135 / 40.1 | element 4, asphere |
| 8 | 14.766 | 5.84 | air | asphere |
| 9 | -51.416 | 1 | 1.6968 / 55.5 | element 5 |
| 10 | 61.434 | 0.15 | air |  |
| 11 | 23.892 | 2.19 | 1.94595 / 18 | element 6 |
| 12 | 59.994 | d12 | air |  |
| 13 | 14.288 | 2.45 | 1.84954 / 40.1 | element 7, asphere |
| 14 | 167.988 | 0.15 | air | asphere |
| 15 | 11.505 | 3.5 | 1.7725 / 49.6 | element 8 |
| 16 | -158.407 | 0.5 | 1.80518 / 25.4 | element 9 |
| 17 | 7.102 | 1.66 | air |  |
| 18 | -787.928 | 1.5 | 1.48749 / 70.2 | element 10 |
| 19 | -37.14 | 1 | air |  |
| 20 | infinity | d20 | air | stop |
| 21 | infinity | d21 | air |  |
| 22 | 149.305 | 4.4 | 1.58313 / 59.4 | element 11 |
| 23 | -32.679 | d23 | air | asphere |
| 24 | infinity | 1.6 | 1.51633 / 64.1 |  |
| 25 | infinity | 1.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -3555.2 | 3.96781E-06 | -7.61401E-09 | 0 | 0 |
| 8 | 0.185296 | 2.96876E-06 | 9.37786E-08 | -5.5019E-10 | 3.591E-12 |
| 13 | -0.435412 | -5.94557E-06 | 1.25897E-07 | -6.81003E-10 | 6.15497E-11 |
| 14 | 110.502 | 4.7642E-06 | -1.87289E-08 | 4.49787E-09 | 0 |
| 23 | 1.42856 | 1.36245E-06 | -1.07968E-07 | 9.40144E-10 | -2.01915E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.43 | mm | 0.0617 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 9.42 | mm | 0.0377 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.82 deg, position 1 | 10.34 | mm | 0.207 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 29.2 | mm | 0.117 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 7.58 | mm | 0.0303 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 21.61 deg, position 2 | 11.57 | mm | 0.231 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 59 | mm | 0.236 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 7.87 | mm | 0.0315 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.26 deg, position 3 | 11.75 | mm | 0.235 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 9.19029), `ih_2` (calculated 11.1609), `ih_3` (calculated
  11.4801): the printed height is that without distortion.
