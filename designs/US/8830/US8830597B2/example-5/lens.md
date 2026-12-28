# Zoom lens, 12 elements, 3.8 to 38.04 mm, f/1.85 to 3

- lens: US8830597B2/example-5
- source: US8830597B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.8 to 38.04
- f_number: 1.85 to 3
- half_field_deg: 33.83 to 4.51
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 12 elements and 4 aspheric surfaces. The focal length is 3.8 to 38.04 mm
at f/1.85 to 3, with a half field of 33.83 to 4.51 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.8 | 1.85 | 33.83 | 0.85 | 31.46 | 7.49 | 0.97 | 6.63 |
| 2 | 17.83 | 2.69 | 9.55 | 21.07 | 11.24 | 0.85 | 4.68 | 9.56 |
| 3 | 38.04 | 3 | 4.51 | 30.63 | 1.68 | 2.68 | 7.81 | 4.61 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.157 | 1.5 | 1.84666 / 23.9 | element 1 |
| 2 | 33.403 | 5.43 | 1.48749 / 70.2 | element 2 |
| 3 | 810.417 | 0.2 | air |  |
| 4 | 35.032 | 3.35 | 1.60311 / 60.6 | element 3 |
| 5 | 181.969 | d5 | air |  |
| 6 | -435.202 | 0.49 | 1.883 / 40.8 | element 4 |
| 7 | 8.122 | 3.2 | air |  |
| 8 | -22.785 | 0.8 | 1.6968 / 55.5 | element 5 |
| 9 | 26.186 | 0.26 | air |  |
| 10 | 16.247 | 2 | 1.92286 / 18.9 | element 6 |
| 11 | 64.624 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 13.293 | 3 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -25.604 | 4.33 | air | asphere |
| 15 | 26.018 | 0.5 | 1.84666 / 23.9 | element 8 |
| 16 | 8.703 | 0.76 | air |  |
| 17 | 10.465 | 3.27 | 1.713 / 53.9 | element 9 |
| 18 | -20.104 | d18 | air |  |
| 19 | -31.746 | 0.5 | 1.58313 / 59.4 | element 10, asphere |
| 20 | 7.996 | d20 | air | asphere |
| 21 | 11.605 | 0.5 | 1.84666 / 23.9 | element 11 |
| 22 | 7.213 | 3.66 | 1.6968 / 55.5 | element 12 |
| 23 | -26.484 | 2.5 | air |  |
| 24 | infinity | 2.38 | 1.544 / 60 |  |
| 25 | infinity | 1.73 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 13 | -2.94588 | 1.17484E-04 | 6.7135E-08 | 1.4627E-08 | 2.63374E-11 | -9.12649E-13 |
| 14 | 3.5498 | 1.55804E-04 | 3.98572E-07 | 1.97233E-08 | -2.51494E-10 | 1.11981E-12 |
| 19 | -54.0403 | 3.06317E-05 | -8.47953E-07 | -1.67404E-07 | -1.40973E-09 | 1.73863E-10 |
| 20 | -0.628974 | 3.39396E-04 | -3.81974E-06 | -2.47412E-07 | 4.00993E-10 | 1.70105E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.8 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.78 | mm | 0.0231 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.83 deg, position 1 | 2.55 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 17.83 | mm | 0.0713 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.78 | mm | 0.0231 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 9.55 deg, position 2 | 3 | mm | 0.06 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 38.04 | mm | 0.152 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.78 | mm | 0.0231 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.51 deg, position 3 | 3 | mm | 0.06 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 2.24974): the printed height is that without distortion.
