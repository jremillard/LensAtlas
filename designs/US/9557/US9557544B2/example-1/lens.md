# Zoom lens, 7 elements, 2.22 to 7.6 mm, f/1.44 to 2.68

- lens: US9557544B2/example-1
- source: US9557544B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.22 to 7.6
- f_number: 1.44 to 2.68
- half_field_deg: 47.5 to 11.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including zoom lens". It has 7 elements and 2 aspheric surfaces. The focal length is 2.22 to 7.6 mm
at f/1.44 to 2.68, with a half field of 47.5 to 11.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 |
|---|---|---|---|---|---|
| 1 | 2.22 | 1.44 | 47.5 | 13.27 | 2.65 |
| 2 | 4.21 | 1.9 | 22 | 5.53 | 4.87 |
| 3 | 7.6 | 2.68 | 11.9 | 1.67 | 8.65 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 101.633 | 0.4 | 1.83481 / 42.7 | element 1 |
| 2 | 13.074 | 0.94 | air |  |
| 3 | -17.693 | 0.4 | 1.804 / 46.6 | element 2 |
| 4 | 5.773 | 1.12 | air |  |
| 5 | 8.244 | 0.89 | 1.95906 / 17.5 | element 3 |
| 6 | 16.752 | d6 | air |  |
| 7 | infinity | -0.5 | air | stop |
| 8 | 6.326 | 2.14 | 1.6935 / 53.2 | element 4, asphere |
| 9 | -23.836 | 0.18 | air | asphere |
| 10 | 7.338 | 1.72 | 1.7725 / 49.6 | element 5 |
| 11 | -50.974 | 0.45 | 1.84666 / 23.9 | element 6 |
| 12 | 3.999 | 1.06 | air |  |
| 13 | 8.681 | 2.18 | 1.6968 / 55.5 | element 7 |
| 14 | -10.775 | d14 | air |  |
| 15 | infinity | 0.8 | 1.51 / 60 |  |
| 16 | infinity | 1.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -0.478616 | -3.92885E-04 | -2.50594E-05 | 1.85523E-06 | -1.48911E-07 |
| 9 | 0 | 4.02576E-04 | -5.57126E-05 | 4.9204E-06 | -2.94804E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.22 | mm | 0.00888 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.27 | mm | 0.0171 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 47.5 deg, position 1 | 1.58 | mm | 0.0316 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 4.21 | mm | 0.0168 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 6.49 | mm | 0.026 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 22.0 deg, position 2 | 1.58 | mm | 0.0316 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 7.6 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 10.27 | mm | 0.0411 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.9 deg, position 3 | 1.58 | mm | 0.0316 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
