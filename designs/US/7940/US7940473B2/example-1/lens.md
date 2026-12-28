# Zoom lens, 12 elements, 5.16 to 80.75 mm, f/1.65 to 3.3

- lens: US7940473B2/example-1
- source: US7940473B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.16 to 80.75
- f_number: 1.65 to 3.3
- half_field_deg: 30.17 to 2.13
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 12 elements and 2 aspheric surfaces. The focal length is 5.16 to 80.75
mm at f/1.65 to 3.3, with a half field of 30.17 to 2.13 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d20 | d23 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.16 | 1.65 | 30.17 | 0.711 | 26.83 | 6.356 | 6.6 | 1.371765 |
| 2 | 26.09 | 2.87 | 6.56 | 19.448 | 8.093 | 2.3 | 10.655 | 1.471069 |
| 3 | 80.75 | 3.3 | 2.13 | 26.031 | 1.51 | 10.559 | 2.397 | 1.481899 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.155 | 1.6 | 1.84666 / 23.8 | element 1 |
| 2 | 28.978 | 6.15 | 1.60311 / 60.6 | element 2 |
| 3 | -396.314 | 0.17 | air |  |
| 4 | 25.337 | 3.5 | 1.6968 / 55.5 | element 3 |
| 5 | 62.366 | d5 | air |  |
| 6 | 62.322 | 0.75 | 1.883 / 40.8 | element 4 |
| 7 | 7.208 | 1.739 | air |  |
| 8 | 16.946 | 0.7 | 1.834 / 37.2 | element 5 |
| 9 | 10.392 | 2.23 | air |  |
| 10 | -19.9 | 0.65 | 1.72 / 50.2 | element 6 |
| 11 | 59.661 | 0.143 | air |  |
| 12 | 16.53 | 1.75 | 1.92286 / 18.9 | element 7 |
| 13 | 3370.896 | d13 | air |  |
| 14 | infinity | 1.65 | air | stop |
| 15 | 11.714 | 2.95 | 1.6935 / 53.2 | element 8, asphere |
| 16 | 77.864 | 2.91 | air |  |
| 17 | 84.521 | 0.6 | 1.84666 / 23.8 | element 9 |
| 18 | 16.567 | 0.452 | air |  |
| 19 | 23.342 | 2.5 | 1.58313 / 59.4 | element 10, asphere |
| 20 | -100.078 | d20 | air |  |
| 21 | 20.982 | 3 | 1.65844 / 50.9 | element 11 |
| 22 | -10.806 | 0.6 | 1.84666 / 23.8 | element 12 |
| 23 | -25.367 | d23 | air |  |
| 24 | infinity | 0.7 | 1.514 / 70 |  |
| 25 | infinity | 0.7 | 1.51633 / 64.1 |  |
| 26 | infinity | 2.6 | air |  |
| 27 | infinity | 0.7 | 1.5 / 60 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | -1 | 6.56E-05 | 2.22E-07 | 3.28E-09 | -5.66E-12 |
| 19 | 0.341 | -1.71E-04 | -6.88E-07 | -1.13E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.16 | mm | 0.0206 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power | position 1 | 11.97 | mm | 0.0479 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 30.17 deg, position 1 | 3 | mm | 0.06 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 26.09 | mm | 0.104 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power | position 2 | 16.83 | mm | 0.0673 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.56 deg, position 2 | 3 | mm | 0.06 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 80.75 | mm | 0.323 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power | position 3 | 8.57 | mm | 0.0404 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.13 deg, position 3 | 3 | mm | 0.06 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 2.87923): the printed height is that without distortion.
- **Doubtful value** `bf_1` (calculated 12.6718): the printed value counts the plates as thickness /
  index, those of the other two positions count them with their thickness.
