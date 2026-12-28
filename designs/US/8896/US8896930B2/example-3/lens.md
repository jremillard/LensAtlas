# Zoom lens, 11 elements, 4 to 63.66 mm, f/1.85 to 3.3

- lens: US8896930B2/example-3
- source: US8896930B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4 to 63.66
- f_number: 1.85 to 3.3
- half_field_deg: 29.34 to 2.02
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with zoom lens". It has 11 elements and 3 aspheric surfaces. The focal length is 4 to 63.66 mm at
f/1.85 to 3.3, with a half field of 29.34 to 2.02 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d14 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 4 | 1.85 | 29.34 | 0.7 | 25.62 | 5.82 | 1.59 |
| 2 | 37.98 | 2.9 | 3.39 | 21.93 | 4.39 | 2.74 | 4.66 |
| 3 | 63.66 | 3.3 | 2.02 | 24.82 | 1.5 | 5.91 | 1.49 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.181 | 1 | 1.84666 / 23.9 | element 1 |
| 2 | 26.676 | 4.7 | 1.60311 / 60.6 | element 2 |
| 3 | -544.079 | 0.18 | air |  |
| 4 | 24.92 | 3.12 | 1.72916 / 54.7 | element 3 |
| 5 | 68.982 | d5 | air |  |
| 6 | 62.312 | 0.65 | 1.883 / 40.8 | element 4 |
| 7 | 5.847 | 2.56 | air |  |
| 8 | -21.65 | 0.6 | 1.804 / 46.6 | element 5 |
| 9 | 17.646 | 0.44 | air |  |
| 10 | 12.073 | 1.54 | 1.92286 / 18.9 | element 6 |
| 11 | 73.728 | d11 | air |  |
| 12 | infinity | 1.3 | air | stop |
| 13 | 18.602 | 1.74 | 1.6935 / 53.2 | element 7, asphere |
| 14 | -48.847 | d14 | air | asphere |
| 15 | 12.623 | 0.6 | 1.80518 / 25.4 | element 8 |
| 16 | 6.184 | 3.02 | 1.60311 / 60.6 | element 9 |
| 17 | -22.932 | d17 | air |  |
| 18 | 40.075 | 0.8 | 1.66998 / 39.3 | element 10, asphere |
| 19 | 7.105 | 3.03 | air |  |
| 20 | 10.719 | 1.86 | 1.60311 / 60.6 | element 11 |
| 21 | -57.581 | 4.31 | air |  |
| 22 | infinity | 2.4 | 1.51633 / 64.1 |  |
| 23 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -1.61404 | -1.86633E-05 | 2.55237E-06 | -6.23835E-08 | 1.26776E-09 |
| 14 | 0 | 5.10805E-05 | 1.63442E-06 | 0 | 0 |
| 18 | 0 | -3.14074E-06 | 4.19374E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.89 | mm | 0.0276 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 29.34 deg, position 1 | 2.25 | mm | 0.045 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 37.98 | mm | 0.152 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 6.89 | mm | 0.0276 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 3.39 deg, position 2 | 2.25 | mm | 0.045 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 63.66 | mm | 0.255 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.89 | mm | 0.0318 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.02 deg, position 3 | 2.25 | mm | 0.045 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 2.14578): the printed height is that without distortion.
