# Zoom lens, 13 elements, 5.39 to 118.08 mm, f/1.65 to 3.71

- lens: US11009677B2/embodiment-3
- source: US11009677B2
- example: Numerical Embodiment 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.39 to 118.08
- f_number: 1.65 to 3.71
- half_field_deg: 36.59 to 1.94
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens, image pickup apparatus including
zoom lens, and image pickup system". It has 13 elements and 3 aspheric surfaces. The focal length is
5.39 to 118.08 mm at f/1.65 to 3.71, with a half field of 36.59 to 1.94 degrees. The table gives 3
positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d14 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.39 | 1.65 | 36.59 | 0.6 | 31.46 | 8.27 | 2.55 | 2.36 |
| 2 | 41.05 | 3.3 | 5.57 | 25.13 | 6.93 | 2.81 | 7.46 | 2.91 |
| 3 | 118.08 | 3.71 | 1.94 | 31.26 | 0.8 | 0.6 | 2.58 | 10.01 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.469 | 1.5 | 1.85478 / 24.8 | element 1 |
| 2 | 31.563 | 6.91 | 1.497 / 81.5 | element 2 |
| 3 | -1654.341 | 0.15 | air |  |
| 4 | 33.328 | 4.31 | 1.83481 / 42.7 | element 3 |
| 5 | 139.064 | d5 | air |  |
| 6 | 89.405 | 0.9 | 1.83481 / 42.7 | element 4 |
| 7 | 8.776 | 5.21 | air |  |
| 8 | -103.937 | 0.7 | 1.83481 / 42.7 | element 5 |
| 9 | 89.28 | 1.25 | air |  |
| 10 | -29.816 | 0.65 | 1.7725 / 49.6 | element 6 |
| 11 | 37.142 | 0.15 | air |  |
| 12 | 22.484 | 1.99 | 1.95906 / 17.5 | element 7 |
| 13 | -20066.46 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 10.946 | 4.48 | 1.58313 / 59.4 | element 8, asphere |
| 16 | 112.417 | 5.32 | air | asphere |
| 17 | 11.308 | 0.6 | 1.85478 / 24.8 | element 9 |
| 18 | 6.13 | 3.4 | 1.48749 / 70.2 | element 10 |
| 19 | 10.769 | 2.34 | air |  |
| 20 | 7.228 | 2.35 | 1.4971 / 81.6 | element 11, asphere |
| 21 | 56.506 | d21 | air | conic |
| 22 | -74.314 | 0.5 | 1.834 / 37.2 | element 12 |
| 23 | 10.75 | d23 | air |  |
| 24 | 14.881 | 2.72 | 1.64769 / 33.8 | element 13 |
| 25 | -23.826 | 2.31 | air |  |
| 26 | infinity | 1.72 | 1.51633 / 64.1 |  |
| 27 | infinity | 2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | -1.03703 | 4.08778E-05 | -1.4938E-07 | 3.24448E-09 | -1.82767E-11 |
| 16 | 0 | -1.67961E-05 | 4.5443E-08 | 0 | 0 |
| 20 | -1.09911 | 1.41145E-04 | 7.99012E-06 | -3.88867E-07 | 1.57087E-08 |
| 21 | 133.69 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.39 | mm | 0.0216 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.45 | mm | 0.0218 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.59 deg, position 1 | 4 | mm | 0.08 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 41.05 | mm | 0.164 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.45 | mm | 0.0218 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 5.57 deg, position 2 | 4 | mm | 0.08 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 118.08 | mm | 0.472 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.45 | mm | 0.059 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.94 deg, position 3 | 4 | mm | 0.08 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 3.76205): the printed height is that without distortion.
