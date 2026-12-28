# Zoom lens, 14 elements, 4 to 174.61 mm, f/2.89 to 7.07

- lens: US9057869B2/example-4
- source: US9057869B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4 to 174.61
- f_number: 2.89 to 7.07
- half_field_deg: 39.79 to 1.27
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Positive-lead type zoom lens and image pickup
apparatus equipped with the same". It has 14 elements and 2 aspheric surfaces. The focal length is 4
to 174.61 mm at f/2.89 to 7.07, with a half field of 39.79 to 1.27 degrees. The table gives 3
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

| position | focal length | F-number | half field (deg) | d5 | d13 | d14 | d20 | d22 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4 | 2.89 | 39.79 | 0.77 | 29.19 | 13.49 | 2 | 2 | 6.78 |
| 2 | 12.42 | 4.93 | 17.32 | 16.15 | 16.4 | 0.3 | 6 | 5.75 | 10.37 |
| 3 | 174.61 | 7.07 | 1.27 | 66.06 | 0.5 | 0.3 | 10 | 10.12 | 4.84 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 120.955 | 1.8 | 1.834 / 37.2 | element 1 |
| 2 | 50.855 | 6 | 1.497 / 81.5 | element 2 |
| 3 | -166.914 | 0.2 | air |  |
| 4 | 42.729 | 3.5 | 1.59282 / 68.6 | element 3 |
| 5 | 111.562 | d5 | air |  |
| 6 | 89.467 | 1 | 2.00069 / 25.5 | element 4 |
| 7 | 8.554 | 3.1 | air |  |
| 8 | 41.06 | 0.7 | 1.59282 / 68.6 | element 5 |
| 9 | 13.775 | 2 | air |  |
| 10 | -62.882 | 0.7 | 1.804 / 46.6 | element 6 |
| 11 | 31.341 | 0.2 | air |  |
| 12 | 16.557 | 1.8 | 1.95906 / 17.5 | element 7 |
| 13 | 259.772 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 9.507 | 3.3 | 1.55332 / 71.7 | element 8, asphere |
| 16 | -135.668 | 2 | air | asphere |
| 17 | 23.658 | 1.3 | 1.83481 / 42.7 | element 9 |
| 18 | 6.156 | 2.9 | 1.497 / 81.5 | element 10 |
| 19 | -61.576 | 0.3 | air |  |
| 20 | infinity | d20 | air |  |
| 21 | -57.6 | 2 | 1.48749 / 70.2 | element 11 |
| 22 | -41.437 | d22 | air |  |
| 23 | -40.175 | 0.7 | 1.48749 / 70.2 | element 12 |
| 24 | 34.105 | 2 | air |  |
| 25 | 27.212 | 2.3 | 1.83481 / 42.7 | element 13 |
| 26 | -11.336 | 0.6 | 1.84666 / 23.8 | element 14 |
| 27 | -70.283 | d27 | air |  |
| 28 | infinity | 1 | 1.51633 / 64.1 |  |
| 29 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | -0.170654 | -1.59984E-06 | 4.66232E-07 | -2.65617E-08 | 5.99053E-10 |
| 16 | 609.888 | 1.36395E-04 | 1.04661E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 8.44 | mm | 0.0338 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 12.42 | mm | 0.0497 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 12.03 | mm | 0.0481 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 174.61 | mm | 0.698 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.5 | mm | 0.0873 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
