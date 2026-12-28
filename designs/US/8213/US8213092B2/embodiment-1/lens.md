# Zoom lens, 8 elements, 4.63 to 34.8 mm, f/2.27 to 7

- lens: US8213092B2/embodiment-1
- source: US8213092B2
- example: Numerical Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.63 to 34.8
- f_number: 2.27 to 7
- half_field_deg: 35.48 to 6.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 8 elements and 4 aspheric surfaces. The focal length is 4.63 to 34.8 mm
at f/2.27 to 7, with a half field of 35.48 to 6.35 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d13 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 4.63 | 2.27 | 35.48 | 30.44 | 1.47 | 2.16 | 3.98 |
| 2 | 18.39 | 4.12 | 11.9 | 4.04 | 8.19 | 6.59 | 9.46 |
| 3 | 34.8 | 7 | 6.35 | 1.72 | 15.29 | 20.6 | 4.98 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -196.035 | 1.3 | 1.84862 / 40 | element 1, asphere |
| 2 | 7.333 | 2.61 | air | asphere |
| 3 | 12.234 | 2 | 1.94595 / 18 | element 2 |
| 4 | 22.2 | d4 | air |  |
| 5 | infinity | -0.6 | air | stop |
| 6 | 9.518 | 2.6 | 1.76414 / 49 | element 3, asphere |
| 7 | 214.141 | 0.39 | air | asphere |
| 8 | 8.427 | 2.35 | 1.804 / 46.6 | element 4 |
| 9 | -22.459 | 0.6 | 2.0033 / 28.3 | element 5 |
| 10 | 5.869 | 2.09 | air |  |
| 11 | 23.556 | 1.7 | 1.744 / 44.8 | element 6 |
| 12 | -27.683 | 0 | air |  |
| 13 | infinity | d13 | air |  |
| 14 | -20.085 | 0.65 | 1.70154 / 41.2 | element 7 |
| 15 | -44.834 | 0 | air |  |
| 16 | infinity | d16 | air |  |
| 17 | 22.89 | 1.65 | 1.60311 / 60.6 | element 8 |
| 18 | -52.715 | d18 | air |  |
| 19 | infinity | 1.3 | 1.51633 / 64.1 |  |
| 20 | infinity | 0.64 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 254.808 | 3.16526E-05 | -2.85365E-07 | 1.3946E-09 | 6.7612E-12 |
| 2 | -1.44612 | 3.27979E-04 | -4.91455E-07 | 4.70003E-09 | 5.68713E-11 |
| 6 | 0.268863 | -7.05822E-05 | 7.96025E-09 | 6.29756E-08 | 1.7798E-09 |
| 7 | -62.8353 | 4.94545E-05 | 1.22402E-06 | 1.49709E-07 | 1.19362E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.63 | mm | 0.0185 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.64 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 35.48 deg, position 1 | 3.3 | mm | 0.066 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 18.39 | mm | 0.0736 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.64 | mm | 0.0092 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 11.9 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 34.8 | mm | 0.139 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.64 | mm | 0.0174 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.35 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `bf_1` (calculated 0.63175), `bf_2` (calculated 0.60556), `bf_3` (calculated
  0.54211): printed BF 0.64 is a fixed nominal value for all positions; the paraxial focus of the
  rounded table differs slightly.
- **Doubtful value** `ih_1` (calculated 2.82174): the printed height is that without distortion.
