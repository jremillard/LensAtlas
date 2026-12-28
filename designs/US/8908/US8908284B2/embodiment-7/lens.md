# Zoom lens, 12 elements, 18.5 to 53.35 mm, f/3.6 to 5.88

- lens: US8908284B2/embodiment-7
- source: US8908284B2
- example: Numerical Embodiment 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 53.35
- f_number: 3.6 to 5.88
- half_field_deg: 36.44 to 10.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus equipped with
zoom lens". It has 12 elements and 3 aspheric surfaces. The focal length is 18.5 to 53.35 mm at
f/3.6 to 5.88, with a half field of 36.44 to 10.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d13 | d21 | d23 | d27 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 18.5 | 3.6 | 36.44 | 0.6 | 9.14 | 3.19 | 4.94 | 8.85 | 13.49 | 0.502164 |
| 2 | 33.8 | 4.73 | 22.01 | 11.65 | 3.03 | 5.47 | 2.67 | 8.92 | 24.11 | 0.490508 |
| 3 | 53.35 | 5.88 | 10.2 | 21.47 | 0.6 | 7.09 | 1.05 | 9.48 | 34.25 | 0.490871 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.377 | 1.7 | 1.84666 / 23.8 | element 1 |
| 2 | 34.328 | 4.8 | 1.72916 / 54.7 | element 2 |
| 3 | 291.565 | d3 | air |  |
| 4 | 45.828 | 1.2 | 1.883 / 40.8 | element 3 |
| 5 | 12.265 | 5.23 | air |  |
| 6 | -43.981 | 1 | 1.83481 / 42.7 | element 4 |
| 7 | 34.823 | 0.16 | air |  |
| 8 | 24.376 | 2.3 | 1.95906 / 17.5 | element 5 |
| 9 | 286.705 | d9 | air |  |
| 10 | 20.886 | 1.25 | 1.7725 / 49.6 | element 6 |
| 11 | 54.345 | d11 | air |  |
| 12 | -16.27 | 0.55 | 1.834 / 37.2 | element 7 |
| 13 | -50.412 | d13 | air |  |
| 14 | 13.537 | 4.25 | 1.72916 / 54.7 | element 8 |
| 15 | -15.268 | 0.6 | 1.84666 / 23.8 | element 9 |
| 16 | -33.337 | 0.8 | air |  |
| 17 | infinity | 2 | air | stop |
| 18 | 36.587 | 1.35 | 1.55332 / 71.7 | element 10, asphere |
| 19 | 95.95 | 2.88 | air | asphere |
| 20 | -92.213 | 0.6 | 1.91082 / 35.3 | element 11 |
| 21 | 29.079 | d21 | air |  |
| 22 | 26.737 | 1.8 | 1.9027 / 31 | element 12 |
| 23 | 47.758 | d23 | air | asphere |
| 24 | infinity | 1.21 | 1.51633 / 64.1 |  |
| 25 | infinity | 1.1 | air |  |
| 26 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 18 | -33.3163 | -1.55986E-04 | -4.62425E-07 | -3.50894E-07 | 1.57963E-08 | -2.45153E-10 |
| 19 | 0 | 2.00254E-05 | 5.90578E-07 | -2.3124E-07 | 1.26439E-08 | -2.16377E-10 |
| 23 | 4.59006 | 5.99849E-07 | 8.01623E-09 | -3.63247E-10 | 1.56772E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.44 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 33.8 | mm | 0.135 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 22.01 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 53.35 | mm | 0.213 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 10.2 deg, position 3 | 9.6 | mm | 0.192 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, conic
  constants.
- **Doubtful value** `ih_1` (calculated 12.5767): the printed height is that without distortion.
