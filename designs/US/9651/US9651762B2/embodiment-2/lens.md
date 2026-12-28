# Zoom lens, 15 elements, 9.76 to 170.79 mm, f/2.88 to 3.9

- lens: US9651762B2/embodiment-2
- source: US9651762B2
- example: Numerical Embodiment 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.76 to 170.79
- f_number: 2.88 to 3.9
- half_field_deg: 36.48 to 2.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 15 elements and 3 aspheric surfaces. The focal length is 9.76 to 170.79
mm at f/2.88 to 3.9, with a half field of 36.48 to 2.75 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d15 | d16 | d22 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 9.76 | 2.88 | 36.48 | 0.84 | 57.87 | 31.05 | 1.49 | 2 |
| 2 | 100.07 | 3.77 | 4.68 | 47.97 | 10.75 | 10.58 | 7.77 | 16.19 |
| 3 | 170.79 | 3.9 | 2.75 | 55.01 | 3.7 | 10.37 | 11.94 | 12.23 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 248.37 | 2.5 | 1.8061 / 33.3 | element 1 |
| 2 | 77.675 | 10.28 | 1.497 / 81.5 | element 2 |
| 3 | -698.008 | 0.17 | air |  |
| 4 | 91.618 | 6.01 | 1.497 / 81.5 | element 3 |
| 5 | 537.755 | 0.17 | air |  |
| 6 | 67.91 | 6.71 | 1.59522 / 67.7 | element 4 |
| 7 | 334.797 | d7 | air |  |
| 8 | 289.89 | 1.6 | 1.95375 / 32.3 | element 5 |
| 9 | 21.335 | 6.84 | air |  |
| 10 | -49.095 | 1 | 1.76385 / 48.5 | element 6 |
| 11 | 60.883 | 0.3 | air |  |
| 12 | 37.288 | 3.58 | 1.95906 / 17.5 | element 7 |
| 13 | -194.245 | 2.22 | air |  |
| 14 | -31.321 | 1 | 1.497 / 81.5 | element 8 |
| 15 | 92.054 | d15 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 20.928 | 6.64 | 1.55332 / 71.7 | element 9, asphere |
| 18 | -104.991 | 7.51 | air | asphere |
| 19 | 54.978 | 0.8 | 1.8061 / 33.3 | element 10 |
| 20 | 18.179 | 3.5 | air |  |
| 21 | 37.606 | 3 | 1.497 / 81.5 | element 11 |
| 22 | 155.488 | d22 | air |  |
| 23 | 25.68 | 6.27 | 1.55332 / 71.7 | element 12, asphere |
| 24 | -30.406 | 0.8 | 1.8061 / 33.3 | element 13 |
| 25 | -58.389 | d25 | air |  |
| 26 | 249.113 | 0.8 | 1.497 / 81.5 | element 14 |
| 27 | 20.12 | 24.19 | air |  |
| 28 | 19.958 | 3.22 | 1.497 / 81.5 | element 15 |
| 29 | 147.512 | 3 | air |  |
| 30 | infinity | 3.5 | 1.51633 / 64.1 |  |
| 31 | infinity | 2.02 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 17 | -4.44096 | 4.94109E-05 | -1.63714E-07 | 5.5929E-10 | -1.3399E-12 | 1.01262E-16 |
| 18 | 0 | 2.45721E-06 | 7.6787E-09 | -9.71622E-11 | 0 | 0 |
| 23 | 0.392497 | -6.7271E-06 | -9.73779E-09 | 1.29738E-11 | -6.26947E-14 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.76 | mm | 0.039 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 7.33 | mm | 0.0293 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.48 deg, position 1 | 7.22 | mm | 0.144 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 100.07 | mm | 0.4 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 7.33 | mm | 0.05 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 4.68 deg, position 2 | 8.2 | mm | 0.164 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 170.79 | mm | 0.683 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 7.33 | mm | 0.0854 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.75 deg, position 3 | 8.2 | mm | 0.164 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 6.4426), `ih_2` (calculated 8.46946), `ih_3` (calculated
  8.50863): the printed height is that without distortion.
