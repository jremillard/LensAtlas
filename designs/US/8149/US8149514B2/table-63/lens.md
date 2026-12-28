# Zoom lens, 7 elements, 4.267 to 20.485 mm, f/2.91 to 6.2

- lens: US8149514B2/table-63
- source: US8149514B2
- example: Table 63, TABLE-US-00063 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.267 to 20.485
- f_number: 2.91 to 6.2
- half_field_deg: 43.25 to 10.03
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 7 elements and 3 aspheric surfaces. The focal length is 4.267 to 20.485 mm at f/2.91 to 6.2,
with a half field of 43.25 to 10.03 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 4.2673 | 2.91435 | 43.2524 | 11.44 | 1.5124 | 3.9732 | 1.024466 |
| 2 | 10.4197 | 4.9643 | 19.5496 | 2.3581 | 7.8769 | 5.2922 | 1.017351 |
| 3 | 20.4845 | 6.19959 | 10.0291 | 0.15 | 23.1427 | 1.6441 | 1.004957 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.473 | 1.35 | 1.883 / 40.8 | element 1, asphere |
| 2 | 4.633 | 1.852 | air | asphere |
| 3 | 6.923 | 1.6 | 1.92287 / 18.9 | element 2 |
| 4 | 10.698 | d4 | air |  |
| 5 | 4.229 | 2 | 1.7725 / 49.6 | element 3, asphere |
| 6 | 9.579 | 0.5 | 1.64769 / 33.8 | element 4 |
| 7 | 3.671 | 0.48 | air |  |
| 8 | 8.295 | 0.5 | 1.76183 / 26.5 | element 5 |
| 9 | 4.004 | 2 | 1.60311 / 60.6 | element 6 |
| 10 | -11.402 | 0.3 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 37.29 | 1.6 | 1.60311 / 60.6 | element 7 |
| 13 | -27.365 | d13 | air |  |
| 14 | infinity | 1.4 | 1.51633 / 64.1 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 3.31285E-04 | -5.35621E-06 | 3.55229E-08 | 0 |
| 2 | -1.43656 | 1.64031E-03 | 1.16442E-05 | 3.54201E-08 | -9.6742E-10 |
| 5 | -0.428742 | -6.17926E-05 | 4.71413E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.2673 | mm | 0.0171 | printed | TABLE-US-00063 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.02447 | mm | 0.006 | printed | TABLE-US-00063 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.2524 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00063 or the text next to it |
| f_2 | focal length | position 2 | 10.4197 | mm | 0.0417 | printed | TABLE-US-00063 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.01735 | mm | 0.006 | printed | TABLE-US-00063 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 19.5496 deg, position 2 | 3.6 | mm | 0.072 | printed | TABLE-US-00063 or the text next to it |
| f_3 | focal length | position 3 | 20.4845 | mm | 0.0819 | printed | TABLE-US-00063 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.00496 | mm | 0.0102 | printed | TABLE-US-00063 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 10.0291 deg, position 3 | 3.6 | mm | 0.072 | printed | TABLE-US-00063 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
