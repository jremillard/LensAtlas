# Zoom lens, 13 elements, 18.5 to 50.1 mm, f/3.6 to 5.88

- lens: US8908284B2/embodiment-6
- source: US8908284B2
- example: Numerical Embodiment 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 50.1
- f_number: 3.6 to 5.88
- half_field_deg: 36.44 to 15.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus equipped with
zoom lens". It has 13 elements and 4 aspheric surfaces. The focal length is 18.5 to 50.1 mm at f/3.6
to 5.88, with a half field of 36.44 to 15.25 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d13 | d19 | d25 | d29 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 18.5 | 3.6 | 36.44 | 0.6 | 12.77 | 4.75 | 1.37 | 2.5 | 11.63 | 0.493504 |
| 2 | 34.43 | 4.77 | 21.64 | 8.76 | 4.43 | 5.72 | 0.4 | 2.5 | 22.68 | 0.504704 |
| 3 | 50.1 | 5.88 | 15.25 | 12.91 | 0.6 | 6.3 | 0.15 | 2.17 | 33.72 | 0.501816 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.19 | 1.7 | 1.92286 / 18.9 | element 1 |
| 2 | 40.237 | 4.75 | 1.7725 / 49.6 | element 2 |
| 3 | 573.674 | d3 | air |  |
| 4 | 45.473 | 1.2 | 1.85135 / 40.1 | element 3 |
| 5 | 10.869 | 7.3 | air | asphere |
| 6 | -24.954 | 1 | 1.7725 / 49.6 | element 4 |
| 7 | -226.662 | 0.15 | air |  |
| 8 | 32.276 | 2.2 | 1.92286 / 18.9 | element 5 |
| 9 | 305.369 | d9 | air |  |
| 10 | 20.159 | 1.9 | 1.7725 / 49.6 | element 6 |
| 11 | -1578.072 | d11 | air |  |
| 12 | -21.285 | 0.55 | 1.83481 / 42.7 | element 7 |
| 13 | 39.963 | d13 | air |  |
| 14 | 13.443 | 3.5 | 1.72916 / 54.7 | element 8 |
| 15 | -14.797 | 0.8 | 1.80809 / 22.8 | element 9 |
| 16 | -27.609 | 0.8 | air |  |
| 17 | infinity | 2 | air | stop |
| 18 | 21.4 | 1.85 | 1.58313 / 59.4 | element 10, asphere |
| 19 | 40.298 | d19 | air | asphere |
| 20 | -154.216 | 0.6 | 1.90366 / 31.3 | element 11 |
| 21 | 25.487 | 6.67 | air |  |
| 22 | 26.255 | 2 | 1.52996 / 55.8 | element 12 |
| 23 | 33.979 | 1.2 | air | asphere |
| 24 | 137.466 | 1.4 | 1.80518 / 25.4 | element 13 |
| 25 | -190.013 | d25 | air |  |
| 26 | infinity | 1.21 | 1.51633 / 64.1 |  |
| 27 | infinity | 1.1 | air |  |
| 28 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | -0.0000424489 | -1.19387E-05 | 1.29199E-08 | -3.04608E-10 | -7.90463E-12 | 0 |
| 18 | -3.61129 | -1.06487E-04 | -6.11011E-06 | -8.02222E-08 | -1.71559E-09 | 6.43346E-11 |
| 19 | -3.06807 | 1.39684E-04 | -5.13683E-06 | -1.03318E-07 | 2.01327E-09 | -1.17453E-12 |
| 23 | 2.66621 | -2.46434E-05 | -7.14075E-08 | 1.40114E-09 | -4.63147E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.44 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 34.43 | mm | 0.138 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 21.64 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 50.1 | mm | 0.2 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 15.25 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 13.0307): the printed height is that without distortion.
