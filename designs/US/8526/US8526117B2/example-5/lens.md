# Zoom lens, 14 elements, 5.01 to 74.89 mm, f/1.85 to 3.8

- lens: US8526117B2/example-5
- source: US8526117B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.01 to 74.89
- f_number: 1.85 to 3.8
- half_field_deg: 34.72 to 2.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with zoom lens". It has 14 elements and 3 aspheric surfaces. The focal length is 5.01 to 74.89 mm at
f/1.85 to 3.8, with a half field of 34.72 to 2.65 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d14 | d20 | d23 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.01 | 1.85 | 34.72 | 1.32 | 15.68 | 28.77 | 2.3 | 9.14 | 7.02 |
| 2 | 20.71 | 3.29 | 9.52 | 13.81 | 5.39 | 19.24 | 9.63 | 14.02 | 2.14 |
| 3 | 74.89 | 3.8 | 2.65 | 18.2 | 2.5 | 2.5 | 24.87 | 14.15 | 2.01 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.988 | 1.3 | 1.84666 / 23.8 | element 1 |
| 2 | 27.921 | 7.21 | 1.51633 / 64.1 | element 2 |
| 3 | 58650.511 | 0.15 | air |  |
| 4 | 26.274 | 4.1 | 1.804 / 46.6 | element 3 |
| 5 | 92.993 | d5 | air |  |
| 6 | 108.709 | 0.9 | 1.883 / 40.8 | element 4 |
| 7 | 8.733 | 3.67 | air |  |
| 8 | -255.028 | 0.9 | 1.83481 / 42.7 | element 5 |
| 9 | 31.082 | 2.03 | air |  |
| 10 | -20.217 | 0.8 | 1.83481 / 42.7 | element 6 |
| 11 | 143.249 | 0.15 | air |  |
| 12 | 34.787 | 2.58 | 1.94595 / 18 | element 7 |
| 13 | -47.845 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 13.587 | 3.86 | 1.58313 / 59.4 | element 8, asphere |
| 16 | -130.486 | 2.58 | air | asphere |
| 17 | 30.426 | 0.83 | 1.84666 / 23.8 | element 9 |
| 18 | 11.592 | 0.37 | air |  |
| 19 | 13.977 | 3.46 | 1.48749 / 70.2 | element 10 |
| 20 | -24.643 | d20 | air |  |
| 21 | -31.192 | 1.17 | 1.84666 / 23.8 | element 11 |
| 22 | -13.69 | 0.7 | 1.58313 / 59.4 | element 12 |
| 23 | 26.776 | d23 | air | asphere |
| 24 | 24.699 | 3.26 | 1.713 / 53.9 | element 13 |
| 25 | -12.504 | 0.8 | 1.94595 / 18 | element 14 |
| 26 | -25.293 | d26 | air |  |
| 27 | infinity | 1.94 | 1.51633 / 64.1 |  |
| 28 | infinity | 1.98 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 15 | 0.212743 | -2.89364E-05 | 3.60505E-08 | -4.99977E-10 |
| 16 | 0 | 5.198E-05 | 1.29888E-07 | 0 |
| 23 | 0 | 4.81034E-05 | -5.23276E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.01 | mm | 0.02 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 10.28 | mm | 0.0411 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 34.72 deg, position 1 | 3.47 | mm | 0.0694 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 20.71 | mm | 0.0828 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.4 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 9.52 deg, position 2 | 3.47 | mm | 0.0694 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 74.89 | mm | 0.3 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.27 | mm | 0.0374 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.65 deg, position 3 | 3.47 | mm | 0.0694 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 3.29611): the printed height is that without distortion.
