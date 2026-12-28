# Zoom lens, 7 elements, 5 to 19 mm, f/2.06 to 5.5

- lens: US8736973B2/example-1
- source: US8736973B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5 to 19
- f_number: 2.06 to 5.5
- half_field_deg: 34.21 to 11.53
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with zoom lens". It has 7 elements and 4 aspheric surfaces. The focal length is 5 to 19 mm at f/2.06
to 5.5, with a half field of 34.21 to 11.53 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d13 | d15 |
|---|---|---|---|---|---|---|
| 1 | 5 | 2.06 | 34.21 | 15.46 | 3.69 | 2.27 |
| 2 | 9.7 | 4 | 21.78 | 6.6 | 9.84 | 2.18 |
| 3 | 19 | 5.5 | 11.53 | 1.99 | 21.78 | 1.99 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.2 | 1.84954 / 40.1 | element 1, asphere |
| 2 | 5.548 | 2.31 | air | asphere |
| 3 | 10.293 | 1.6 | 1.92286 / 18.9 | element 2 |
| 4 | 21.778 | d4 | air |  |
| 5 | infinity | 0.5 | air | stop |
| 6 | 6.486 | 2.3 | 1.7433 / 49.3 | element 3, asphere |
| 7 | 275.04 | 0.2 | air | asphere |
| 8 | 6.768 | 1.65 | 1.7725 / 49.6 | element 4 |
| 9 | 48.2 | 0.5 | 2.00069 / 25.5 | element 5 |
| 10 | 3.987 | 1.65 | air |  |
| 11 | 11.981 | 1.4 | 1.83481 / 42.7 | element 6 |
| 12 | 65.41 | 0.6 | air |  |
| 13 | infinity | d13 | air |  |
| 14 | 16.391 | 1.7 | 1.48749 / 70.2 | element 7 |
| 15 | -21.482 | d15 | air |  |
| 16 | infinity | 0.95 | 1.51633 / 64.1 |  |
| 17 | infinity | 1.05 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -754512000 | -1.88618E-04 | 6.44928E-06 | -6.21908E-08 | -6.47132E-14 |
| 2 | -2.34707 | 1.05626E-03 | -2.43088E-05 | 1.14036E-06 | -1.85511E-08 |
| 6 | -0.183908 | -2.23674E-04 | 2.76144E-09 | -1.83041E-07 | -4.63046E-09 |
| 7 | 4867.18 | -5.3513E-05 | -6.71896E-07 | 4.03626E-07 | -4.2351E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.05 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 34.21 deg, position 1 | 3.4 | mm | 0.068 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 9.7 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.05 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 21.78 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 19 | mm | 0.076 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.05 | mm | 0.0095 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.53 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `bf_1` (calculated 1.05978), `bf_2` (calculated 1.06148), `bf_3` (calculated
  1.07728): BF is the table's last distance (same at all positions); the paraxial focus from the
  rounded data and variable spaces differs slightly.
- **Doubtful values** `ih_1` (calculated 3.02412), `ih_2` (calculated 3.71956): the printed height
  is that without distortion.
