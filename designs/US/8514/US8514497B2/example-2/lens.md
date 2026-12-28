# Zoom lens, 7 elements, 4.43 to 21.02 mm, f/2.88 to 6.18

- lens: US8514497B2/example-2
- source: US8514497B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.43 to 21.02
- f_number: 2.88 to 6.18
- half_field_deg: 41.15 to 10.44
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 7 elements and 3 aspheric surfaces. The focal length is 4.43 to 21.02 mm at f/2.88
to 6.18, with a half field of 41.15 to 10.44 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 4.43 | 2.88 | 41.15 | 13.09 | 3.15 | 2.49 | 1.003718 |
| 2 | 9.1 | 4.53 | 23.07 | 4.83 | 8.53 | 2.49 | 1.017514 |
| 3 | 21.02 | 6.18 | 10.44 | 0.4 | 22.27 | 2.39 | 1.093702 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -321.478 | 1.05 | 2.082 / 30.4 | element 1 |
| 2 | 5.979 | 1.57 | air | asphere |
| 3 | 10.908 | 1.65 | 2.18013 / 15.5 | element 2 |
| 4 | 28.499 | d4 | air |  |
| 5 | 7.38 | 1.47 | 1.84954 / 40.1 | element 3, asphere |
| 6 | -155.074 | 0.2 | air |  |
| 7 | 5.759 | 1.58 | 1.6968 / 55.5 | element 4 |
| 8 | -18.858 | 0.4 | 1.80518 / 25.4 | element 5 |
| 9 | 3.81 | 0.91 | air |  |
| 10 | -22.397 | 0.87 | 1.6968 / 55.5 | element 6 |
| 11 | -9.861 | 0.5 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 57.572 | 1.43 | 1.6935 / 53.2 | element 7, asphere |
| 14 | -17.59 | d14 | air |  |
| 15 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -2.64766 | 1.12719E-03 | -2.2316E-05 | 5.79278E-07 | -8.21851E-09 |
| 5 | 0.209358 | -3.46638E-04 | -6.2685E-06 | 2.56315E-07 | -1.19124E-08 |
| 13 | -2050.86 | 4.20507E-04 | -3.30081E-05 | 1.21213E-06 | -1.79862E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.43 | mm | 0.0177 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.99 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.15 deg, position 1 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 9.1 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.99 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 23.07 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 21.02 | mm | 0.0841 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.99 | mm | 0.0105 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 10.44 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `bf_1` (calculated 1.00372): BF printed as one rounded constant for all zoom
  positions; paraxial focus of the printed table is 1.0037 (0.99 printed).
- **Doubtful values** `ih_1` (calculated 3.27585), `ih_2` (calculated 3.80194): the printed height
  is that without distortion.
- **Doubtful value** `bf_2` (calculated 1.01751): BF printed as one rounded constant for all zoom
  positions; paraxial focus of the printed table is 1.0175 (0.99 printed).
- **Doubtful value** `bf_3` (calculated 1.0937): BF printed as one rounded constant for all zoom
  positions; paraxial focus of the printed table is 1.0937 (0.99 printed).
