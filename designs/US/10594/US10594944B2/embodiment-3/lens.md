# Zoom lens, 18 elements, 24.7 to 114.99 mm, f/4.12

- lens: US10594944B2/embodiment-3
- source: US10594944B2
- example: Numerical Embodiment 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.7 to 114.99
- f_number: 4.12
- half_field_deg: 41.21 to 10.66
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 18 elements and 5 aspheric surfaces. The focal length is 24.7 to 114.99
mm at f/4.12, with a half field of 41.21 to 10.66 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 | d23 | d29 | d34 |
|---|---|---|---|---|---|---|---|---|
| 1 | 24.7 | 4.12 | 41.21 | 2.52 | 23.45 | 2 | 7.86 | 37.88 |
| 2 | 50 | 4.12 | 23.4 | 22.24 | 10.51 | 5.77 | 4.09 | 46.94 |
| 3 | 114.99 | 4.12 | 10.66 | 43.51 | 1.4 | 8.86 | 1 | 61.6 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.65 | air |  |
| 2 | 166.778 | 1.8 | 1.92286 / 20.9 | element 1 |
| 3 | 84.075 | 8.06 | 1.6968 / 55.5 | element 2 |
| 4 | 2992.036 | 0.15 | air |  |
| 5 | 52.903 | 6.03 | 1.7725 / 49.6 | element 3 |
| 6 | 95.507 | d6 | air |  |
| 7 | 108.805 | 1.2 | 1.854 / 40.4 | element 4, asphere |
| 8 | 14.817 | 7.71 | air | asphere |
| 9 | -31.872 | 1 | 1.91082 / 35.3 | element 5 |
| 10 | 74.348 | 0.15 | air |  |
| 11 | 46.576 | 4.81 | 1.89286 / 20.4 | element 6 |
| 12 | -40.474 | 1.33 | air |  |
| 13 | -21.744 | 1.2 | 1.90043 / 37.4 | element 7 |
| 14 | -31.301 | d14 | air |  |
| 15 | infinity | 0 | air |  |
| 16 | 34.171 | 3.45 | 1.497 / 81.5 | element 8 |
| 17 | 276.967 | 1.27 | air |  |
| 18 | infinity | 0.02 | air | stop |
| 19 | 27.12 | 1.3 | 2.00069 / 25.5 | element 9 |
| 20 | 16.666 | 8.59 | 1.59522 / 67.7 | element 10 |
| 21 | -83.122 | 0.15 | air |  |
| 22 | 70.781 | 4.02 | 1.58313 / 59.4 | element 11, asphere |
| 23 | -73.314 | d23 | air |  |
| 24 | -52.048 | 3.38 | 1.84666 / 23.9 | element 12 |
| 25 | -16.921 | 0.8 | 1.7725 / 49.5 | element 13 |
| 26 | 48.547 | 2.91 | air | asphere |
| 27 | -74.465 | 1.61 | 1.738 / 32.3 | element 14 |
| 28 | -49.815 | 1 | 1.6968 / 55.5 | element 15 |
| 29 | 575.566 | d29 | air |  |
| 30 | 94.645 | 6.4 | 1.58313 / 59.4 | element 16, asphere |
| 31 | -25.902 | 0.15 | air |  |
| 32 | -155.181 | 7.02 | 1.53775 / 74.7 | element 17 |
| 33 | -19.216 | 2 | 2.00069 / 25.5 | element 18 |
| 34 | -48.362 | d34 | air |  |
| 35 | infinity | 1.2 | 1.51633 / 64.1 |  |
| 36 | infinity | 3.33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | 9.75944E-06 | -2.20135E-08 | 4.80283E-11 | 8.65193E-15 |
| 8 | 0 | -2.64921E-06 | -3.44175E-08 | 4.10905E-11 | -5.13889E-13 |
| 22 | 0 | -1.27213E-05 | 1.7192E-09 | 1.78439E-11 | 1.15123E-13 |
| 26 | 0 | -5.30386E-06 | 1.17191E-08 | 1.27946E-11 | -1.04782E-13 |
| 30 | 0 | -6.9079E-06 | 6.91316E-09 | 2.46451E-11 | -6.23289E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.7 | mm | 0.0988 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 42 | mm | 0.168 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.21 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 51.06 | mm | 0.204 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 23.4 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 114.99 | mm | 0.46 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 65.72 | mm | 0.263 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 10.66 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 20.8678), `ih_2` (calculated 22.4301), `ih_3` (calculated
  22.199): the printed height is that without distortion.
