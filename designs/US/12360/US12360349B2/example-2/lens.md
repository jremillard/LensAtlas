# Zoom lens, 14 elements, 9.28 to 17.46 mm, f/4.12

- lens: US12360349B2/example-2
- source: US12360349B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.28 to 17.46
- f_number: 4.12
- half_field_deg: 63.97 to 51.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 14 elements and 3 aspheric surfaces. The focal length is 9.28 to 17.46 mm at
f/4.12, with a half field of 63.97 to 51.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d10 | d16 | d22 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 9.28 | 4.12 | 63.97 | 20.04 | 3.45 | 3.11 | 13 |
| 2 | 13.27 | 4.12 | 56.44 | 8.07 | 2.91 | 3.72 | 17.96 |
| 3 | 17.46 | 4.12 | 51.1 | 1.47 | 2.24 | 4.37 | 23 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.256 | 2.2 | 1.72916 / 54.7 | element 1, asphere |
| 2 | 17.118 | 2.79 | air | asphere |
| 3 | 24.198 | 1.4 | 2.001 / 29.1 | element 2 |
| 4 | 15.482 | 9.78 | air |  |
| 5 | 93.291 | 1.3 | 1.72916 / 54.7 | element 3 |
| 6 | 17.451 | 5.47 | air |  |
| 7 | -89.287 | 1.3 | 1.497 / 81.5 | element 4 |
| 8 | 25.838 | 0.2 | air |  |
| 9 | 22.822 | 5.58 | 1.738 / 32.3 | element 5 |
| 10 | -84.298 | d10 | air |  |
| 11 | infinity | 1.24 | air | stop |
| 12 | 16.172 | 1 | 1.98612 / 16.5 | element 6 |
| 13 | 11.597 | 5.85 | 1.51742 / 52.4 | element 7 |
| 14 | -16.472 | 1 | 1.90043 / 37.4 | element 8 |
| 15 | 16.494 | 3.89 | 1.8081 / 22.8 | element 9 |
| 16 | -32.381 | d16 | air |  |
| 17 | 15.972 | 1.2 | 2.0509 / 26.9 | element 10 |
| 18 | 12.131 | 8.38 | 1.497 / 81.5 | element 11 |
| 19 | -36.138 | 0.15 | air |  |
| 20 | 20.739 | 1.2 | 1.95375 / 32.3 | element 12 |
| 21 | 10.634 | 11.55 | 1.43875 / 94.7 | element 13 |
| 22 | 51.02 | d22 | air |  |
| 23 | -42.509 | 1.5 | 2.00069 / 25.5 | element 14, asphere |
| 24 | -81.533 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 3.68563E-06 | 1.13383E-08 | -5.34353E-11 | 9.9213E-14 | -9.28575E-17 | 3.46574E-20 |
| 2 | -2.88595 | 4.69727E-05 | -2.52131E-08 | 5.96275E-11 | -4.24223E-13 | 4.44692E-16 | 2.58187E-20 |
| 23 | 0 | -5.67278E-05 | 1.43835E-07 | -3.07928E-09 | 9.76724E-12 | 1.90744E-14 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.28 | mm | 0.0371 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13 | mm | 0.052 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 63.97 deg, position 1 | 19 | mm | 0.38 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 13.27 | mm | 0.0531 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 17.96 | mm | 0.0718 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 56.44 deg, position 2 | 20 | mm | 0.4 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 17.46 | mm | 0.0698 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 23 | mm | 0.092 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 51.1 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 16.7958), `ih_2` (calculated 19.5395), `ih_3` (calculated
  22.2348): the printed height is that without distortion.
