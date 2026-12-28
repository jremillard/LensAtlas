# Zoom lens, 13 elements, 4.11 to 211.23 mm, f/2.87 to 7.07

- lens: US9057869B2/example-1
- source: US9057869B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.11 to 211.23
- f_number: 2.87 to 7.07
- half_field_deg: 39.03 to 1.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Positive-lead type zoom lens and image pickup
apparatus equipped with the same". It has 13 elements and 2 aspheric surfaces. The focal length is
4.11 to 211.23 mm at f/2.87 to 7.07, with a half field of 39.03 to 1.05 degrees. The table gives 3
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

| position | focal length | F-number | half field (deg) | d5 | d13 | d14 | d20 | d22 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.11 | 2.87 | 39.03 | 0.8 | 29.19 | 13.49 | 2.2 | 3.78 | 9.03 |
| 2 | 12.54 | 4.93 | 17.18 | 15.68 | 16.41 | 0.3 | 6.64 | 5.93 | 15.01 |
| 3 | 211.23 | 7.07 | 1.05 | 63.9 | 0.53 | 0.3 | 13.22 | 14.08 | 6.14 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 121.795 | 1.8 | 1.834 / 37.2 | element 1 |
| 2 | 49.164 | 6 | 1.497 / 81.5 | element 2 |
| 3 | -173.017 | 0.2 | air |  |
| 4 | 42.006 | 3.5 | 1.59282 / 68.6 | element 3 |
| 5 | 125.211 | d5 | air |  |
| 6 | 88.754 | 1 | 2.001 / 29.1 | element 4 |
| 7 | 8.499 | 3.1 | air |  |
| 8 | 34.955 | 0.7 | 1.51633 / 64.1 | element 5 |
| 9 | 15.31 | 2 | air |  |
| 10 | -46.368 | 0.7 | 1.804 / 46.6 | element 6 |
| 11 | 31.226 | 0.2 | air |  |
| 12 | 16.99 | 1.8 | 1.95906 / 17.5 | element 7 |
| 13 | 207.278 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 9.436 | 3.3 | 1.55332 / 71.7 | element 8, asphere |
| 16 | -138.882 | 2 | air | asphere |
| 17 | 23.833 | 1.3 | 1.83481 / 42.7 | element 9 |
| 18 | 6.103 | 2.9 | 1.497 / 81.5 | element 10 |
| 19 | -56.502 | 0.3 | air |  |
| 20 | infinity | d20 | air |  |
| 21 | -46.085 | 0.7 | 1.48749 / 70.2 | element 11 |
| 22 | 28.739 | d22 | air |  |
| 23 | 27.523 | 2.3 | 1.83481 / 42.7 | element 12 |
| 24 | -12.487 | 0.6 | 1.84666 / 23.8 | element 13 |
| 25 | -63.058 | d25 | air |  |
| 26 | infinity | 1 | 1.51633 / 64.1 |  |
| 27 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | -0.190668 | -5.52586E-06 | 3.05369E-07 | -3.33145E-08 | 8.54E-10 |
| 16 | 563.494 | 1.29451E-04 | 3.84312E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.11 | mm | 0.0164 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 12.54 | mm | 0.0502 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 211.23 | mm | 0.845 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
