# Zoom lens, 18 elements, 15.5 to 82.17 mm, f/3.53 to 5.85

- lens: US8467135B2/embodiment-2
- source: US8467135B2
- example: Numerical Embodiment 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.5 to 82.17
- f_number: 3.53 to 5.85
- half_field_deg: 41.39 to 9.44
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens with high optical performance and
image pickup apparatus having the same". It has 18 elements and 3 aspheric surfaces. The focal
length is 15.5 to 82.17 mm at f/3.53 to 5.85, with a half field of 41.39 to 9.44 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d15 | d21 | d24 | d31 |
|---|---|---|---|---|---|---|---|---|
| 1 | 15.5 | 3.53 | 41.39 | 2.4 | 17.46 | 1.69 | 11.13 | 35.46 |
| 2 | 37.96 | 4.67 | 19.79 | 22.01 | 7.8 | 8.6 | 4.22 | 45.51 |
| 3 | 82.17 | 5.85 | 9.44 | 35.47 | 1.93 | 12.25 | 0.57 | 57.91 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 104.486 | 1.9 | 1.84666 / 23.8 | element 1 |
| 2 | 51.175 | 7.33 | 1.618 / 63.4 | element 2 |
| 3 | 390.135 | 0.15 | air |  |
| 4 | 44.425 | 5.07 | 1.804 / 46.6 | element 3 |
| 5 | 104.789 | d5 | air |  |
| 6 | 144.729 | 0.05 | 1.5164 / 52.2 | element 4, asphere |
| 7 | 73.635 | 1.2 | 1.883 / 40.8 | element 5 |
| 8 | 10.743 | 5.84 | air |  |
| 9 | -28.262 | 0.9 | 1.883 / 40.8 | element 6 |
| 10 | 31.401 | 0.15 | air |  |
| 11 | 24.422 | 5.07 | 1.8061 / 33.3 | element 7 |
| 12 | -26.192 | 0.56 | air |  |
| 13 | -20.525 | 0.9 | 1.804 / 46.6 | element 8 |
| 14 | 74.657 | 2.99 | 1.80518 / 25.4 | element 9 |
| 15 | -38.539 | d15 | air |  |
| 16 | infinity | 1.18 | air | stop |
| 17 | 33.996 | 4 | 1.62588 / 35.7 | element 10 |
| 18 | -31 | 0.15 | air |  |
| 19 | 31.669 | 3.11 | 1.497 / 81.5 | element 11 |
| 20 | -22.214 | 0.9 | 1.84666 / 23.8 | element 12 |
| 21 | 292.753 | d21 | air |  |
| 22 | -40.156 | 1.1 | 1.85135 / 40.1 | element 13, asphere |
| 23 | 19.401 | 2.21 | 1.84666 / 23.8 | element 14 |
| 24 | 149.411 | d24 | air |  |
| 25 | 37.445 | 5.46 | 1.48749 / 70.2 | element 15 |
| 26 | -24.749 | 0.15 | air |  |
| 27 | 63.867 | 5.78 | 1.48749 / 70.2 | element 16 |
| 28 | -18.806 | 1.6 | 1.834 / 37.2 | element 17 |
| 29 | 258.479 | 0.8 | air | asphere |
| 30 | -151.302 | 2.83 | 1.48749 / 70.2 | element 18 |
| 31 | -30.761 | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 4.27383E-05 | -1.94337E-07 | 5.58378E-10 | -7.6075E-13 |
| 22 | 0 | 1.22082E-06 | -1.51414E-08 | -1.23396E-09 | 2.56497E-11 |
| 29 | 0 | 1.3658E-05 | 7.98818E-10 | -3.66214E-11 | 5.68128E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.5 | mm | 0.062 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 35.46 | mm | 0.142 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.39 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 37.96 | mm | 0.152 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 45.51 | mm | 0.182 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 19.79 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 82.17 | mm | 0.329 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 57.91 | mm | 0.232 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 9.44 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 13.1385), `ih_2` (calculated 14.0224): the printed height
  is that without distortion.
