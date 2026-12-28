# Zoom lens, 12 elements, 4.61 to 87.75 mm, f/3.61 to 7

- lens: US8792181B2/example-4
- source: US8792181B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.61 to 87.75
- f_number: 3.61 to 7
- half_field_deg: 35.84 to 2.53
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 12 elements and 4 aspheric surfaces. The focal length is 4.61 to 87.75
mm at f/3.61 to 7, with a half field of 35.84 to 2.53 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d20 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.61 | 3.61 | 35.84 | 0.69 | 16.42 | 1.74 | 3.21 | 5.82 |
| 2 | 21.13 | 5.03 | 10.39 | 12.67 | 4.35 | 6.58 | 6.25 | 11.37 |
| 3 | 87.75 | 7 | 2.53 | 21.97 | 0.45 | 9.68 | 17.74 | 3.52 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.151 | 0.8 | 1.84666 / 23.9 | element 1 |
| 2 | 22.52 | 3.2 | 1.497 / 81.5 | element 2 |
| 3 | 515.629 | 0.1 | air |  |
| 4 | 26.169 | 2 | 1.713 / 53.9 | element 3 |
| 5 | 132.397 | d5 | air |  |
| 6 | 391.184 | 0.4 | 1.883 / 40.8 | element 4 |
| 7 | 5.455 | 3 | air |  |
| 8 | -18.834 | 0.4 | 1.804 / 46.6 | element 5 |
| 9 | 24.814 | 0.1 | air |  |
| 10 | 11.418 | 1.29 | 1.95906 / 17.5 | element 6 |
| 11 | 51.209 | d11 | air |  |
| 12 | 8.39 | 1.3 | 1.62263 / 58.2 | element 7, asphere |
| 13 | -32.244 | 1.1 | air | asphere |
| 14 | infinity | 1.3 | air | stop |
| 15 | 15.471 | 0.5 | 1.84666 / 23.9 | element 8 |
| 16 | 6.858 | 0.46 | air |  |
| 17 | 49.184 | 1.4 | 1.55332 / 71.7 | element 9, asphere |
| 18 | -10.061 | d18 | air | asphere |
| 19 | -228.017 | 0.4 | 1.883 / 40.8 | element 10 |
| 20 | 30.607 | d20 | air |  |
| 21 | 15.069 | 2.5 | 1.7725 / 49.6 | element 11 |
| 22 | -49.627 | 0.5 | 1.92286 / 18.9 | element 12 |
| 23 | -294.25 | d23 | air |  |
| 24 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 25 | infinity | 1.33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | -0.366538 | -3.98545E-06 | 6.99669E-05 | -8.71255E-06 | 5.68608E-07 |
| 13 | 0 | 5.34427E-04 | 8.74582E-05 | -1.24782E-05 | 8.26184E-07 |
| 17 | 0 | 7.93569E-04 | 4.38395E-05 | -1.11448E-05 | 6.07158E-07 |
| 18 | -8.36986 | -7.24864E-04 | 4.26216E-05 | -3.08174E-06 | -1.50666E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.61 | mm | 0.0184 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 7.68 | mm | 0.0307 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 35.84 deg, position 1 | 3.33 | mm | 0.0666 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 21.13 | mm | 0.0845 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 13.23 | mm | 0.0529 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 10.39 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 87.75 | mm | 0.351 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.38 | mm | 0.0439 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.53 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 2.92418), `ih_3` (calculated 3.96592): the printed height
  is that without distortion.
