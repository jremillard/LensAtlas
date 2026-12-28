# Zoom lens, 10 elements, 5.269 to 12.372 mm, f/2.07 to 2.86

- lens: US8537268B2/embodiment-10
- source: US8537268B2
- example: Embodiment 10, TABLE-US-00029 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.269 to 12.372
- f_number: 2.07 to 2.86
- half_field_deg: 45.65 to 21.12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 10 elements and 4 aspheric surfaces. The focal length is 5.269 to 12.372 mm at f/2.07 to
2.86, with a half field of 45.65 to 21.12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d15 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.2695 | 2.06994 | 45.6513 | 20.6195 | 4.7442 | 4.2983 | 3.6306 | 0.882957 |
| 2 | 8.0435 | 2.39281 | 31.5157 | 9.0131 | 4.1037 | 5.6196 | 5.1036 | 0.877732 |
| 3 | 12.372 | 2.86402 | 21.1194 | 1.5 | 3 | 7.3944 | 7.7983 | 0.87956 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.278 | 2.4 | 1.8047 / 41 | element 1 |
| 2 | 7.494 | 4.524 | air | asphere |
| 3 | 12.809 | 2.148 | 1.94595 / 18 | element 2 |
| 4 | 17.575 | d4 | air |  |
| 5 | 12.017 | 1.75 | 1.80359 / 40.8 | element 3, asphere |
| 6 | 863.369 | 0.005 | 1.56732 / 42.8 | element 4 |
| 7 | 863.369 | 0.5 | 1.8061 / 33.3 | element 5 |
| 8 | 14.633 | d8 | air |  |
| 9 | infinity | 0.3 | air | stop |
| 10 | 10.721 | 3 | 1.68863 / 52.8 | element 6, asphere |
| 11 | -29.134 | 0.303 | air |  |
| 12 | 13.135 | 2.057 | 1.83481 / 42.7 | element 7 |
| 13 | -15.287 | 0.005 | 1.56732 / 42.8 | element 8 |
| 14 | -15.287 | 0.658 | 1.7552 / 27.5 | element 9 |
| 15 | 5.966 | d15 | air |  |
| 16 | 16.547 | 2.5 | 1.60602 / 57.4 | element 10 |
| 17 | -73.927 | d17 | air | asphere |
| 18 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -1.31819 | 2.4042E-04 | 2.98275E-07 | 2.67594E-09 | 1.34408E-11 | -2.46367E-20 |
| 5 | 3.19653 | -2.55826E-04 | -7.46403E-06 | 1.55843E-07 | -9.75799E-09 | 7.77587E-20 |
| 10 | -0.33776 | -1.98834E-04 | 2.3015E-06 | -1.86669E-07 | 4.76364E-09 | 0 |
| 17 | 0 | 3.17013E-06 | 4.73217E-06 | -8.64215E-07 | 5.82238E-08 | -1.4695E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.2695 | mm | 0.0211 | printed | TABLE-US-00029 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.88296 | mm | 0.006 | printed | TABLE-US-00029 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.6513 deg, position 1 | 4.625 | mm | 0.0925 | printed | TABLE-US-00029 or the text next to it |
| f_2 | focal length | position 2 | 8.0435 | mm | 0.0322 | printed | TABLE-US-00029 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.87774 | mm | 0.006 | printed | TABLE-US-00029 or the text next to it |
| f_3 | focal length | position 3 | 12.372 | mm | 0.0495 | printed | TABLE-US-00029 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.87958 | mm | 0.00619 | printed | TABLE-US-00029 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
