# Zoom lens, 11 elements, 12.4 to 29.1 mm, f/4.1

- lens: US12625353B2/example-3
- source: US12625353B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.4 to 29.1
- f_number: 4.1
- half_field_deg: 47.91 to 25.02
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and apparatus including the same".
It has 11 elements and 2 aspheric surfaces. The focal length is 12.4 to 29.1 mm at f/4.1, with a
half field of 47.91 to 25.02 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d16 | d20 |
|---|---|---|---|---|---|---|
| 1 | 12.4 | 4.1 | 47.91 | 19.99 | 1.66 | 2.58 |
| 2 | 18.69 | 4.1 | 36.15 | 10.92 | 2.03 | 11.29 |
| 3 | 29.1 | 4.1 | 25.02 | 1.84 | 5.63 | 16.76 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.706 | 1 | 1.7725 / 49.6 | element 1 |
| 2 | 14.414 | 5.2 | air |  |
| 3 | -441.444 | 1 | 1.59282 / 68.6 | element 2 |
| 4 | 16.131 | 3.3 | air |  |
| 5 | 21.292 | 3.27 | 1.84666 / 23.8 | element 3 |
| 6 | 38.733 | d6 | air |  |
| 7 | -260.84 | 2.46 | 1.48749 / 70.2 | element 4 |
| 8 | -33.213 | 2 | air |  |
| 9 | infinity | 2 | air | stop |
| 10 | 20.926 | 4.64 | 1.8515 / 40.8 | element 5 |
| 11 | -18.671 | 0.22 | air |  |
| 12 | -17.428 | 0.8 | 1.85478 / 24.8 | element 6 |
| 13 | 218.347 | 4.07 | air |  |
| 14 | 28.492 | 1 | 1.72916 / 54.7 | element 7 |
| 15 | 9.356 | 5.18 | 1.497 / 81.5 | element 8 |
| 16 | -24.952 | d16 | air |  |
| 17 | -22.72 | 0.8 | 1.57099 / 50.8 | element 9 |
| 18 | 148.402 | 1.72 | air |  |
| 19 | -23.196 | 2 | 1.5311 / 55.9 | element 10, asphere |
| 20 | -30.564 | d20 | air | asphere |
| 21 | -120 | 4.34 | 1.7725 / 49.6 | element 11 |
| 22 | -27.692 | 12.79 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 19 | 0 | 2.94393E-04 | 7.13003E-07 | -1.72892E-08 |
| 20 | 0 | 3.24911E-04 | 1.01599E-06 | -1.72183E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.4 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 12.79 | mm | 0.0512 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 47.91 deg, position 1 | 11.38 | mm | 0.228 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 18.69 | mm | 0.0748 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 12.79 | mm | 0.0512 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 36.15 deg, position 2 | 12.87 | mm | 0.257 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 29.1 | mm | 0.116 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 12.79 | mm | 0.0512 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 25.02 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `bf_2` (calculated 12.7262), `bf_3` (calculated 12.7254): printed BF is the
  same rounded design value for all positions; the paraxial focus differs from it by about 0.06 mm.
