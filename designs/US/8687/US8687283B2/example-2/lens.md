# Zoom lens, 12 elements, 5.2 to 66.35 mm, f/3.07 to 6.35

- lens: US8687283B2/example-2
- source: US8687283B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.2 to 66.35
- f_number: 3.07 to 6.35
- half_field_deg: 33.54 to 2.98
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 12 elements and 4 aspheric surfaces. The focal length is 5.2 to 66.35 mm at f/3.07
to 6.35, with a half field of 33.54 to 2.98 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d21 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.2 | 3.07 | 33.54 | 0.5 | 17.05 | 0.83 | 2.69 | 7.63 |
| 2 | 23.36 | 4.94 | 8.4 | 9.57 | 3.43 | 14.44 | 3.81 | 6.5 |
| 3 | 66.35 | 6.35 | 2.98 | 15.41 | 0.3 | 17.57 | 9.1 | 1.14 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.134 | 1.1 | 1.84666 / 23.8 | element 1 |
| 2 | 21.087 | 4.24 | 1.497 / 81.5 | element 2 |
| 3 | -4957.011 | 0.1 | air |  |
| 4 | 20.999 | 2.69 | 1.713 / 53.9 | element 3 |
| 5 | 91.593 | d5 | air |  |
| 6 | 76.557 | 1.05 | 1.85135 / 40.1 | element 4 |
| 7 | 6.734 | 2.87 | air | asphere |
| 8 | -12.636 | 0.6 | 1.883 / 40.8 | element 5 |
| 9 | 10.638 | 0.42 | air |  |
| 10 | 11.91 | 1.81 | 1.94595 / 18 | element 6 |
| 11 | -85.156 | 0.8 | air |  |
| 12 | infinity | 8 | 1.834 / 37.2 |  |
| 13 | infinity | d13 | air |  |
| 14 | 9.166 | 3.19 | 1.55332 / 71.7 | element 7, asphere |
| 15 | -80.894 | 1 | air | asphere |
| 16 | infinity | 1 | air | stop |
| 17 | 11.303 | 0.6 | 1.84666 / 23.8 | element 8 |
| 18 | 7.527 | 1.72 | air |  |
| 19 | 14.004 | 3.5 | 1.51742 / 52.4 | element 9 |
| 20 | -8.773 | 0.6 | 1.8061 / 33.3 | element 10 |
| 21 | -18.354 | d21 | air |  |
| 22 | -44.473 | 0.7 | 1.7725 / 49.6 | element 11 |
| 23 | 15.525 | d23 | air |  |
| 24 | 10.526 | 4.04 | 1.48749 / 70.2 | element 12, asphere |
| 25 | -17.054 | d25 | air |  |
| 26 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 27 | infinity | 4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0.142262 | -5.30387E-05 | -3.49821E-06 | -4.89416E-08 | 1.11079E-08 |
| 14 | -0.173657 | -4.02661E-05 | -1.12563E-06 | 1.77782E-08 | 0 |
| 15 | 17.6223 | 7.94322E-05 | 0 | 0 | 0 |
| 24 | 0 | -1.62823E-04 | 5.7322E-08 | -1.50667E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.2 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 4 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.54 deg, position 1 | 3.45 | mm | 0.069 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 23.36 | mm | 0.0934 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 4 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 8.4 deg, position 2 | 3.45 | mm | 0.069 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 66.35 | mm | 0.265 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 4 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.98 deg, position 3 | 3.45 | mm | 0.069 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 3.06118): the printed height is that without distortion.
- **Doubtful value** `bf_3` (calculated 3.9266): printed BF 4.00 is constant over zoom; the paraxial
  focus from the rounded spaces is 3.93.
