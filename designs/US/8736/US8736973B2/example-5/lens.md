# Zoom lens, 7 elements, 5 to 18.4 mm, f/2.06 to 5.4

- lens: US8736973B2/example-5
- source: US8736973B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5 to 18.4
- f_number: 2.06 to 5.4
- half_field_deg: 34.24 to 11.89
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with zoom lens". It has 7 elements and 5 aspheric surfaces. The focal length is 5 to 18.4 mm at
f/2.06 to 5.4, with a half field of 34.24 to 11.89 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d14 | d16 |
|---|---|---|---|---|---|---|
| 1 | 5 | 2.06 | 34.24 | 15.25 | 3.04 | 2.41 |
| 2 | 11.63 | 4.6 | 18.43 | 4.49 | 11.52 | 2.23 |
| 3 | 18.4 | 5.4 | 11.89 | 1.51 | 20.01 | 2.06 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4155.627 | 0.5 | 1.84954 / 40.1 | element 1, asphere |
| 2 | 5.962 | 2.22 | air | asphere |
| 3 | 9.85 | 1.7 | 1.92286 / 18.9 | element 2 |
| 4 | 19.092 | d4 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | infinity | 0.5 | air |  |
| 7 | 7.193 | 1.81 | 1.6935 / 53.2 | element 3, asphere |
| 8 | 122.645 | 0.55 | air | asphere |
| 9 | 6.306 | 1.61 | 1.6968 / 55.5 | element 4 |
| 10 | -11.995 | 0.5 | 1.90366 / 31.3 | element 5 |
| 11 | 4.864 | 0.61 | air |  |
| 12 | 11.653 | 1.01 | 1.8061 / 40.7 | element 6 |
| 13 | 69.822 | 0.8 | air | asphere |
| 14 | infinity | d14 | air |  |
| 15 | 11.334 | 2.82 | 1.60311 / 60.6 | element 7 |
| 16 | 54.008 | d16 | air |  |
| 17 | infinity | 0.3 | air |  |
| 18 | infinity | 0.7 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 20 | infinity | 0.43 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -754512000 | 2.09226E-04 | 1.70339E-06 | -1.19755E-07 | 1.3528E-09 |
| 2 | -2.62077 | 1.29671E-03 | 1.56574E-05 | -9.03408E-07 | 1.5365E-08 |
| 7 | 0.0879607 | 1.06168E-04 | 2.4474E-05 | 4.22372E-07 | 4.53528E-08 |
| 8 | -6769.06 | 5.74591E-04 | -2.28618E-06 | 3.8775E-06 | -8.81234E-08 |
| 13 | -43.3148 | 4.78756E-04 | -5.5854E-05 | 5.50432E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.43 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 34.24 deg, position 1 | 3.4 | mm | 0.068 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 11.63 | mm | 0.0465 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.43 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 18.43 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 18.4 | mm | 0.0736 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.43 | mm | 0.0092 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.89 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `bf_1` (calculated 0.416887), `bf_2` (calculated 0.4088), `bf_3` (calculated
  0.367712): BF is the table's last distance (same at all positions); the paraxial focus from the
  rounded data and variable spaces differs slightly.
- **Doubtful values** `ih_1` (calculated 3.01702), `ih_2` (calculated 3.77956): the printed height
  is that without distortion.
