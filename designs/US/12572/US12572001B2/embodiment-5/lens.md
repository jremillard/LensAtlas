# Zoom lens, 12 elements, 15.53 to 29.15 mm, f/4.6 to 5.59

- lens: US12572001B2/embodiment-5
- source: US12572001B2
- example: Numerical Embodiment 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.53 to 29.15
- f_number: 4.6 to 5.59
- half_field_deg: 49.2 to 35.66
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image capture apparatus having
the same". It has 12 elements and 2 aspheric surfaces. The focal length is 15.53 to 29.15 mm at
f/4.6 to 5.59, with a half field of 49.2 to 35.66 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d17 | d19 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 15.53 | 4.6 | 49.2 | 32.68 | 4.32 | 10.14 | 2.4 | 15.7 |
| 2 | 20.47 | 5.01 | 43.44 | 17.17 | 4.5 | 6.17 | 2.92 | 23.59 |
| 3 | 29.15 | 5.59 | 35.66 | 1.2 | 5.63 | 3.93 | 9.77 | 24.2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.254 | 1.8 | 2.0509 / 26.9 | element 1 |
| 2 | 19.398 | 6.82 | air |  |
| 3 | 135.195 | 1.4 | 1.95375 / 32.3 | element 2 |
| 4 | 30.089 | 5.41 | air |  |
| 5 | -47.967 | 1.3 | 1.497 / 81.5 | element 3 |
| 6 | 37.077 | 0.19 | air |  |
| 7 | 35.891 | 7.61 | 1.82283 / 30.8 | element 4 |
| 8 | -62.958 | d8 | air |  |
| 9 | 100 | 1 | 1.53458 / 47.9 | element 5 |
| 10 | 20 | 2.47 | 1.84733 / 42.8 | element 6 |
| 11 | -7293.532 | 3.2 | air |  |
| 12 | infinity | 6.7 | air | stop |
| 13 | 20.31 | 3.45 | 1.56657 / 68.8 | element 7 |
| 14 | -23.439 | 0.77 | air |  |
| 15 | -17.148 | 1 | 1.90043 / 37.4 | element 8 |
| 16 | 58.384 | 4.41 | 1.497 / 81.5 | element 9 |
| 17 | -15.093 | d17 | air |  |
| 18 | -22.042 | 1.1 | 1.85 / 35 | element 10 |
| 19 | -73.968 | d19 | air |  |
| 20 | 123.352 | 4.61 | 1.5138 / 54.6 | element 11, asphere |
| 21 | -32.035 | d21 | air | asphere |
| 22 | -43.536 | 1.5 | 1.88449 / 39 | element 12 |
| 23 | -87.118 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 20 | 0 | 7.78121E-06 | -1.41841E-07 | 1.32693E-09 | -7.58503E-12 |
| 21 | 0 | 4.9377E-05 | -4.36212E-08 | 1.50692E-09 | -6.87281E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.53 | mm | 0.0621 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 15.7 | mm | 0.0628 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 49.2 deg, position 1 | 18 | mm | 0.36 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 20.47 | mm | 0.0819 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 23.59 | mm | 0.0944 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 43.44 deg, position 2 | 19.38 | mm | 0.388 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 29.15 | mm | 0.117 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 24.2 | mm | 0.0968 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 35.66 deg, position 3 | 20.92 | mm | 0.418 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, conic
  constants.
- **Doubtful values** `ih_1` (calculated 15.5014), `ih_2` (calculated 17.614), `ih_3` (calculated
  20.2548): the printed height is that without distortion.
