# Zoom lens, 9 elements, 6.12 to 21 mm, f/2.06 to 5.06

- lens: US8243370B2/example-4
- source: US8243370B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.12 to 21
- f_number: 2.06 to 5.06
- half_field_deg: 34.08 to 12.49
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus". It has
9 elements and 6 aspheric surfaces. The focal length is 6.12 to 21 mm at f/2.06 to 5.06, with a half
field of 34.08 to 12.49 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d17 | d19 |
|---|---|---|---|---|---|---|
| 1 | 6.12 | 2.06 | 34.08 | 17.93 | 4.73 | 3.4 |
| 2 | 13.49 | 3.67 | 19.02 | 6.04 | 13.72 | 3.41 |
| 3 | 21 | 5.06 | 12.49 | 2.59 | 23.03 | 3.09 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13061.912 | 1.5 | 1.84954 / 40.1 | element 1, asphere |
| 2 | 6.285 | 2.57 | air | asphere |
| 3 | 12.282 | 1.9 | 1.92286 / 18.9 | element 2 |
| 4 | 28.59 | d4 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | infinity | 0.4 | air |  |
| 7 | 7.451 | 2.7 | 1.76414 / 49 | element 3, asphere |
| 8 | 384.175 | 0.15 | air | asphere |
| 9 | 7.835 | 2.1 | 1.6968 / 55.5 | element 4 |
| 10 | -31.213 | 0.5 | 2.0033 / 28.3 | element 5 |
| 11 | 4.838 | 1.09 | air |  |
| 12 | 18.613 | 1.6 | 1.744 / 44.8 | element 6 |
| 13 | -11.5 | 0.5 | 1.7725 / 49.6 | element 7 |
| 14 | 22.093 | 0.5 | air |  |
| 15 | 15.705 | 1.25 | 1.7725 / 49.6 | element 8 |
| 16 | -69.049 | 0 | air |  |
| 17 | infinity | d17 | air |  |
| 18 | 21.713 | 2 | 1.58313 / 59.4 | element 9, asphere |
| 19 | -124.152 | d19 | air | asphere |
| 20 | infinity | 1 | 1.51633 / 64.1 |  |
| 21 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -754512000 | -7.92076E-05 | 1.37788E-06 | -8.343E-09 | 6.51295E-12 |
| 2 | -2.23444 | 6.60364E-04 | -8.78286E-06 | 1.77727E-07 | -1.5588E-09 |
| 7 | -0.310882 | -4.88442E-05 | 1.70793E-07 | -2.2434E-08 | 7.27768E-10 |
| 8 | 7217.68 | -1.37404E-05 | 5.61129E-07 | 1.03849E-08 | -3.42753E-09 |
| 18 | 0.182166 | 2.6387E-05 | -2.2157E-07 | -5.9253E-09 | 0 |
| 19 | -141.474 | 2.19192E-05 | 5.56289E-07 | -1.94427E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.12 | mm | 0.0245 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.6 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 34.08 deg, position 1 | 4.14 | mm | 0.0828 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 13.49 | mm | 0.054 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.6 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 19.02 deg, position 2 | 4.65 | mm | 0.093 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 21 | mm | 0.084 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.6 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 12.49 deg, position 3 | 4.65 | mm | 0.093 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 3.71533), `ih_2` (calculated 4.5467): the printed height is
  that without distortion.
