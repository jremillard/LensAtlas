# Zoom lens, 13 elements, 4.42 to 210 mm, f/3.5 to 6.69

- lens: US8792047B2/example-1
- source: US8792047B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.42 to 210
- f_number: 3.5 to 6.69
- half_field_deg: 37.01 to 1.06
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 13 elements and 2 aspheric surfaces. The focal length is 4.42 to 210 mm
at f/3.5 to 6.69, with a half field of 37.01 to 1.06 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d20 | d22 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.42 | 3.5 | 37.01 | 0.75 | 36.13 | 9.95 | 1.78 | 4.83 | 9.91 |
| 2 | 14.21 | 4.71 | 15.25 | 16.57 | 14.08 | 3.01 | 4.91 | 4.88 | 18.3 |
| 3 | 210 | 6.69 | 1.06 | 61.72 | 1.05 | 0.35 | 8.04 | 25.25 | 8.47 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 90.708 | 1.45 | 1.91082 / 35.3 | element 1 |
| 2 | 49.795 | 5.25 | 1.497 / 81.5 | element 2 |
| 3 | -190.397 | 0.05 | air |  |
| 4 | 41.126 | 3.3 | 1.497 / 81.5 | element 3 |
| 5 | 123.046 | d5 | air |  |
| 6 | 179.721 | 0.75 | 1.83481 / 42.7 | element 4 |
| 7 | 8.496 | 5.18 | air |  |
| 8 | -31.844 | 0.6 | 1.7725 / 49.6 | element 5 |
| 9 | 31.844 | 0.16 | air |  |
| 10 | 17.277 | 1.95 | 1.95906 / 17.5 | element 6 |
| 11 | 59.314 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 10.093 | 2.7 | 1.55332 / 71.7 | element 7, asphere |
| 14 | -160.645 | 2.04 | air | asphere |
| 15 | 28.628 | 0.6 | 1.804 / 46.6 | element 8 |
| 16 | 10.527 | 0.35 | air |  |
| 17 | 15.21 | 0.6 | 2.001 / 29.1 | element 9 |
| 18 | 10.945 | 2.4 | 1.497 / 81.5 | element 10 |
| 19 | -25.732 | 1.07 | air |  |
| 20 | infinity | d20 | air |  |
| 21 | 115.143 | 0.7 | 1.48749 / 70.2 | element 11 |
| 22 | 24.705 | d22 | air |  |
| 23 | 25.06 | 2.2 | 1.883 / 40.8 | element 12 |
| 24 | -25.06 | 0.5 | 2.00069 / 25.5 | element 13 |
| 25 | -2946.068 | d25 | air |  |
| 26 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 27 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | -0.270434 | -5.69285E-05 | -5.23498E-08 | -8.93644E-10 |
| 14 | 0 | 2.46102E-05 | 1.7329E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.42 | mm | 0.0177 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 11.44 | mm | 0.0458 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.01 deg, position 1 | 3.33 | mm | 0.0666 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 14.21 | mm | 0.0568 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 19.83 | mm | 0.0793 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 15.25 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 210 | mm | 0.84 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 10 | mm | 0.105 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.06 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (calculated 2.88482): the printed height is that without distortion.
