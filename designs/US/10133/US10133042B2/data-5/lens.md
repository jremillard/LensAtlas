# Zoom lens, 14 elements, 3.36 to 168 mm, f/1.8 to 5.4

- lens: US10133042B2/data-5
- source: US10133042B2
- example: Numerical Data 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.36 to 168
- f_number: 1.8 to 5.4
- half_field_deg: 38.79 to 1.02
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 14 elements and 4 aspheric surfaces. The focal length is 3.36 to 168 mm
at f/1.8 to 5.4, with a half field of 38.79 to 1.02 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d14 | d19 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 3.36 | 1.8 | 38.79 | 0.8 | 41.03 | 4.83 | 0.7 |
| 2 | 45.82 | 3.2 | 3.75 | 29.53 | 8.09 | 2.67 | 7.06 |
| 3 | 168 | 5.4 | 1.02 | 35.92 | 1 | 9.73 | 0.7 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.636 | 1.25 | 2.00069 / 25.5 | element 1 |
| 2 | 40.259 | 5.01 | 1.497 / 81.5 | element 2 |
| 3 | 391.301 | 0.1 | air |  |
| 4 | 42.66 | 3.39 | 1.59522 / 67.7 | element 3 |
| 5 | 240.889 | 0.1 | air |  |
| 6 | 37.683 | 2.36 | 1.59522 / 67.7 | element 4 |
| 7 | 73.692 | d7 | air |  |
| 8 | 209.196 | 0.4 | 1.88202 / 37.2 | element 5 |
| 9 | 6.229 | 3.98 | air | asphere |
| 10 | -20.73 | 0.4 | 2.001 / 29.1 | element 6 |
| 11 | 56.873 | 0.2 | air |  |
| 12 | 15.713 | 2.36 | 1.95906 / 17.5 | element 7 |
| 13 | -16.763 | 0.4 | 2.001 / 29.1 | element 8 |
| 14 | 58.806 | d14 | air |  |
| 15 | infinity | 0.5 | air | stop |
| 16 | 10.537 | 4.49 | 1.6935 / 53.2 | element 9, asphere |
| 17 | -62.242 | 0.2 | air | asphere |
| 18 | 11.382 | 0.8 | 2.001 / 29.1 | element 10 |
| 19 | 7.816 | d19 | air |  |
| 20 | 12.419 | 2.74 | 1.55332 / 71.7 | element 11, asphere |
| 21 | -11.222 | 0.5 | 1.92286 / 18.9 | element 12 |
| 22 | -18.307 | d22 | air |  |
| 23 | 133.906 | 0.5 | 1.883 / 40.8 | element 13 |
| 24 | 9.17 | 0.97 | air |  |
| 25 | infinity | 8 | 1.90366 / 31.3 |  |
| 26 | infinity | 3.3 | air |  |
| 27 | 11.299 | 1.69 | 1.54814 / 45.8 | element 14 |
| 28 | -29.479 | 4.3 | air |  |
| 29 | infinity | 1.44 | 1.51633 / 64.1 |  |
| 30 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 9 | -0.146424 | 0 | -7.57898E-07 | 2.90676E-08 |
| 16 | -0.940436 | 3.75799E-05 | -3.80078E-07 | 1.13048E-08 |
| 17 | -248.207 | -3.0865E-05 | 9.95002E-07 | 0 |
| 20 | 2.35209 | -1.94932E-04 | -4.64176E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.36 | mm | 0.0134 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.75 | mm | 0.023 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.79 deg, position 1 | 2.7 | mm | 0.054 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 45.82 | mm | 0.183 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.75 | mm | 0.023 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 3.75 deg, position 2 | 3 | mm | 0.06 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 168 | mm | 0.672 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.75 | mm | 0.084 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.02 deg, position 3 | 3 | mm | 0.06 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (calculated 2.45063): the printed height is that without distortion.
