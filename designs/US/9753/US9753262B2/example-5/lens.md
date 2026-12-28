# Zoom lens, 9 elements, 12.88 to 48.6 mm, f/2.8 to 5

- lens: US9753262B2/example-5
- source: US9753262B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.88 to 48.6
- f_number: 2.8 to 5
- half_field_deg: 35.45 to 13.03
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and imaging apparatus having the
same". It has 9 elements and 8 aspheric surfaces. The focal length is 12.88 to 48.6 mm at f/2.8 to
5, with a half field of 35.45 to 13.03 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d13 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 12.88 | 2.8 | 35.45 | 29.77 | 3.42 | 2.71 | 0.8 |
| 2 | 23.1 | 3.5 | 24.37 | 12.51 | 5.61 | 6.53 | 4.01 |
| 3 | 48.6 | 5 | 13.03 | 0.41 | 12.54 | 17.71 | 5.17 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -50.467 | 1 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 16.021 | 3 | air | asphere |
| 3 | 51.134 | 2.14 | 2.00178 / 19.3 | element 2, asphere |
| 4 | -350 | d4 | air |  |
| 5 | infinity | -0.1 | air |  |
| 6 | 20.562 | 2.95 | 1.76238 / 35.9 | element 3, asphere |
| 7 | -92.582 | 0.5 | air | asphere |
| 8 | 17.542 | 3.52 | 1.59141 / 61 | element 4 |
| 9 | -224.839 | 0.5 | 1.87229 / 22.1 | element 5 |
| 10 | 16.071 | 1.77 | air |  |
| 11 | infinity | 8.5 | air | stop |
| 12 | 27.679 | 3.36 | 1.5938 / 60.9 | element 6 |
| 13 | -39.756 | d13 | air | asphere |
| 14 | 38.187 | 2 | 1.54553 / 64.4 | element 7 |
| 15 | infinity | 2.16 | air |  |
| 16 | -13.723 | 0.7 | 1.85135 / 40.1 | element 8, asphere |
| 17 | 293.381 | d17 | air | asphere |
| 18 | 68.682 | 4 | 1.83902 / 38.4 | element 9 |
| 19 | -51.872 | d19 | air |  |
| 20 | infinity | 1.55 | 1.51633 / 64.1 |  |
| 21 | infinity | 3.31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 1.13733E-05 | -6.65008E-08 | 1.25579E-10 |
| 2 | 0 | -2.26305E-05 | 2.41249E-08 | -6.972E-10 |
| 3 | 0 | 4.36681E-06 | 8.2551E-08 | -7.00216E-11 |
| 6 | -1.07279 | 5.86527E-06 | -5.25221E-08 | 0 |
| 7 | 0 | 8.68413E-06 | -5.85609E-08 | 0 |
| 13 | 0 | 0 | 6.81143E-08 | 3.19707E-10 |
| 16 | 0 | 3.33715E-05 | 1.29365E-06 | -1.3816E-08 |
| 17 | 0 | 3.33381E-05 | 7.31822E-07 | -1.02029E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.88 | mm | 0.0515 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.14 | mm | 0.0206 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 35.45 deg, position 1 | 9.17 | mm | 0.183 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 23.1 | mm | 0.0924 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 8.35 | mm | 0.0334 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 24.37 deg, position 2 | 10.46 | mm | 0.209 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 48.6 | mm | 0.194 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 9.51 | mm | 0.038 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 13.03 deg, position 3 | 11.25 | mm | 0.225 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 7.8596), `ih_2` (calculated 9.92793): the printed height is
  that without distortion.
