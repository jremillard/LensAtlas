# Zoom lens, 11 elements, 5.13 to 77.6 mm, f/3.58 to 6.08

- lens: US9372327B2/example-1
- source: US9372327B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.13 to 77.6
- f_number: 3.58 to 6.08
- half_field_deg: 33.6 to 2.86
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image-pickup apparatus having
the same". It has 11 elements and 2 aspheric surfaces. The focal length is 5.13 to 77.6 mm at f/3.58
to 6.08, with a half field of 33.6 to 2.86 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d19 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 5.13 | 3.58 | 33.6 | 0.7 | 22.68 | 5.5 | 5.84 |
| 2 | 32.66 | 5.1 | 6.77 | 21.5 | 3.74 | 4.88 | 15.82 |
| 3 | 77.6 | 6.08 | 2.86 | 29.28 | 1.39 | 21.28 | 6.61 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.484 | 1 | 1.85478 / 24.8 | element 1 |
| 2 | 28.329 | 2.9 | 1.497 / 81.5 | element 2 |
| 3 | 209.407 | 0.2 | air |  |
| 4 | 30.289 | 2.2 | 1.6968 / 55.5 | element 3 |
| 5 | 124.464 | d5 | air |  |
| 6 | 139.397 | 0.65 | 1.804 / 46.6 | element 4 |
| 7 | 6.596 | 3.74 | air |  |
| 8 | -17.756 | 0.5 | 1.6968 / 55.5 | element 5 |
| 9 | 53.777 | 0.2 | air |  |
| 10 | 15.073 | 1.25 | 1.95906 / 17.5 | element 6 |
| 11 | 45.148 | d11 | air |  |
| 12 | infinity | 0.46 | air | stop |
| 13 | 5.525 | 2.2 | 1.55332 / 71.7 | element 7, asphere |
| 14 | -24.638 | 0.59 | air | asphere |
| 15 | 14.539 | 0.7 | 1.8061 / 33.3 | element 8 |
| 16 | 4.821 | 0.4 | air |  |
| 17 | 7.733 | 1.4 | 1.48749 / 70.2 | element 9 |
| 18 | 17.589 | 0.9 | air |  |
| 19 | infinity | d19 | air |  |
| 20 | 18.2 | 1.85 | 1.7725 / 49.6 | element 10 |
| 21 | -39.183 | 0.5 | 1.80518 / 25.4 | element 11 |
| 22 | 104.375 | d22 | air |  |
| 23 | infinity | 1 | 1.51633 / 64.1 |  |
| 24 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -0.0277412 | -4.95264E-04 | -1.36656E-05 | 3.07429E-07 | -3.98209E-08 |
| 14 | -10.8538 | 1.07778E-04 | -2.95978E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.13 | mm | 0.0205 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 7.5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.6 deg, position 1 | 3.41 | mm | 0.0682 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 32.66 | mm | 0.131 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 17.48 | mm | 0.0699 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.77 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 77.6 | mm | 0.31 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 8.27 | mm | 0.0388 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.86 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, stop.
- **Doubtful value** `ih_1` (calculated 3.01244): the printed height is that without distortion.
