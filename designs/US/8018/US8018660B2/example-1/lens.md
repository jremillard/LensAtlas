# Zoom lens, 11 elements, 4.22 to 62.17 mm, f/1.85 to 3.2

- lens: US8018660B2/example-1
- source: US8018660B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.22 to 62.17
- f_number: 1.85 to 3.2
- half_field_deg: 28.06 to 2.07
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
including the same". It has 11 elements and 2 aspheric surfaces. The focal length is 4.22 to 62.17
mm at f/1.85 to 3.2, with a half field of 28.06 to 2.07 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 4.22 | 1.85 | 28.06 | 0.65 | 19.88 | 6.2 | 6.15 |
| 2 | 27.15 | 2.96 | 4.74 | 16.3 | 4.23 | 2.36 | 9.99 |
| 3 | 62.17 | 3.2 | 2.07 | 19.73 | 0.8 | 8.3 | 4.05 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.308 | 1.15 | 1.84666 / 23.9 | element 1 |
| 2 | 20.841 | 4.3 | 1.60311 / 60.6 | element 2 |
| 3 | infinity | 0.2 | air |  |
| 4 | 19.937 | 2.6 | 1.6968 / 55.5 | element 3 |
| 5 | 55.328 | d5 | air |  |
| 6 | 36.632 | 0.6 | 1.883 / 40.8 | element 4 |
| 7 | 4.951 | 2.24 | air |  |
| 8 | -22.767 | 0.6 | 1.7725 / 49.6 | element 5 |
| 9 | 12.886 | 0.54 | air |  |
| 10 | 9.947 | 1.4 | 1.92286 / 18.9 | element 6 |
| 11 | 42.747 | d11 | air |  |
| 12 | 10.73 | 2.55 | 1.58313 / 59.4 | element 7, asphere |
| 13 | -37.223 | 1.4 | air | asphere |
| 14 | infinity | 2.3 | air | stop |
| 15 | 76.986 | 0.6 | 1.76182 / 26.5 | element 8 |
| 16 | 9.6 | 0.22 | air |  |
| 17 | 12.605 | 2 | 1.48749 / 70.2 | element 9 |
| 18 | -23.245 | d18 | air |  |
| 19 | 15.256 | 1.8 | 1.7725 / 49.6 | element 10 |
| 20 | -19.828 | 0.55 | 1.92286 / 18.9 | element 11 |
| 21 | -50.464 | d21 | air |  |
| 22 | infinity | 1.5 | 1.51633 / 64.1 |  |
| 23 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0.216457 | -2.58526E-05 | -1.06474E-06 | 3.81986E-08 | -8.07093E-10 |
| 13 | 0 | 1.85304E-04 | -5.42864E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.22 | mm | 0.0169 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 8.14 | mm | 0.0326 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 28.06 deg, position 1 | 2.25 | mm | 0.045 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 27.15 | mm | 0.109 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 11.98 | mm | 0.0479 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 4.74 deg, position 2 | 2.25 | mm | 0.045 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 62.17 | mm | 0.249 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.04 | mm | 0.0311 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.07 deg, position 3 | 2.25 | mm | 0.045 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 2.16321): the printed height is that without distortion.
