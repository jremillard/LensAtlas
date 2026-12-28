# Zoom lens, 11 elements, 3.7 to 60 mm, f/1.85 to 3

- lens: US7589908B2/example-6
- source: US7589908B2
- example: Numerical Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.7 to 60
- f_number: 1.85 to 3
- half_field_deg: 35.09 to 2.56
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 11 elements and 2 aspheric surfaces. The focal length is 3.7 to 60 mm at f/1.85 to
3, with a half field of 35.09 to 2.56 degrees. The table gives 3 positions.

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
| 1 | 3.7 | 1.85 | 35.09 | 0.65 | 20.33 | 3.03 | 4.65 |
| 2 | 16.57 | 2.7 | 9.19 | 13.31 | 4.67 | 2.68 | 9.18 |
| 3 | 60 | 3 | 2.56 | 21.57 | 0.71 | 9.79 | 1.99 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.284 | 1.1 | 1.84666 / 23.9 | element 1 |
| 2 | 21.289 | 4.6 | 1.48749 / 70.2 | element 2 |
| 3 | -2362.697 | 0.15 | air |  |
| 4 | 21.472 | 2.6 | 1.62299 / 58.2 | element 3 |
| 5 | 80.353 | d5 | air |  |
| 6 | 80.089 | 0.7 | 1.83481 / 42.7 | element 4 |
| 7 | 5.841 | 2.9 | air |  |
| 8 | -35.147 | 0.6 | 1.6968 / 55.5 | element 5 |
| 9 | 10.825 | 0.6 | air |  |
| 10 | 9.712 | 1.4 | 1.94595 / 18 | element 6 |
| 11 | 23.307 | d11 | air |  |
| 12 | 8.079 | 2.3 | 1.48749 / 70.2 | element 7, asphere |
| 13 | -45.307 | 1.3 | air | asphere |
| 14 | infinity | 2.2 | air | stop |
| 15 | -73.979 | 0.6 | 1.80518 / 25.4 | element 8 |
| 16 | 10.851 | 0.2 | air |  |
| 17 | 18.493 | 1.6 | 1.7725 / 49.6 | element 9 |
| 18 | -17.273 | d18 | air |  |
| 19 | 13.406 | 1.75 | 1.6968 / 55.5 | element 10 |
| 20 | -31.321 | 0.55 | 1.84666 / 23.9 | element 11 |
| 21 | -177.88 | d21 | air |  |
| 22 | infinity | 2 | 1.51633 / 64.1 |  |
| 23 | infinity | 1.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0.0138117 | -1.66276E-04 | 9.47481E-07 | -9.38919E-08 |
| 13 | -6.38981 | 1.94512E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.7 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 7.67 | mm | 0.0307 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 35.09 deg, position 1 | 2.6 | mm | 0.052 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 16.57 | mm | 0.0663 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 12.19 | mm | 0.0488 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 9.19 deg, position 2 | 2.68 | mm | 0.0536 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 60 | mm | 0.24 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.01 | mm | 0.03 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.56 deg, position 3 | 2.68 | mm | 0.0536 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 2.41733): the printed height is that without distortion.
