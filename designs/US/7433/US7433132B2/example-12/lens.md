# Zoom lens, 9 elements, 6.68 to 45.16 mm, f/3.36 to 5.08

- lens: US7433132B2/example-12
- source: US7433132B2
- example: Example 12, TABLE-US-00012 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.68 to 45.16
- f_number: 3.36 to 5.08
- half_field_deg: 34.03 to 4.88
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and electronic image pickup
apparatus using the same". It has 9 elements and 7 aspheric surfaces. The focal length is 6.68 to
45.16 mm at f/3.36 to 5.08, with a half field of 34.03 to 4.88 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d8 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 6.68 | 3.36 | 34.03 | 0.3 | 12.85 | 3.3 | 5.39 |
| 2 | 16.98 | 4.91 | 13.25 | 5.32 | 7.83 | 12.5 | 4.14 |
| 3 | 45.16 | 5.08 | 4.88 | 11.9 | 1.78 | 13.6 | 3.02 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.182 | 0.9 | 1.94595 / 17.98 | element 1 |
| 2 | 14.569 | 3.48 | 1.59201 / 67.07 | element 2 |
| 3 | -52.115 | d3 | air | asphere |
| 4 | -34.097 | 0.7 | 1.8061 / 40.92 | element 3, asphere |
| 5 | 14.105 | 2.22 | air | asphere |
| 6 | -13.219 | 0.6 | 1.883 / 40.76 | element 4 |
| 7 | 10.602 | 1.93 | 1.94595 / 17.98 | element 5 |
| 8 | infinity | d8 | air |  |
| 9 | infinity | 0 | air | stop |
| 10 | 5.288 | 2.43 | 1.497 / 81.54 | element 6, asphere |
| 11 | -17.296 | 0.1 | air | asphere |
| 12 | 7.329 | 2 | 1.762 / 40.1 | element 7 |
| 13 | infinity | 0.41 | 1.71736 / 29.52 | element 8 |
| 14 | 3.564 | d14 | air |  |
| 15 | 22.281 | 2.44 | 1.58313 / 59.38 | element 9, asphere |
| 16 | -22.281 | d16 | air | asphere |
| 17 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 18 | infinity | 1.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -14.625 | 1.26268E-05 | 2.89083E-09 | -5.21489E-10 | 3.54481E-12 |
| 4 | -123.195 | -1.13231E-05 | -1.61794E-06 | 2.27459E-07 | -3.24892E-09 |
| 5 | 4.125 | 8.01581E-05 | -1.19119E-05 | 1.8016E-07 | 1.16109E-08 |
| 10 | -2.714 | 1.47977E-03 | -2.7813E-05 | 4.58287E-07 | -4.11026E-09 |
| 11 | 7.374 | 5.6061E-04 | 1.44138E-08 | 5.31566E-07 | 4.29532E-09 |
| 15 | 0.183 | 4.69985E-05 | 8.18509E-06 | -4.46999E-07 | 8.5167E-09 |
| 16 | 0.183 | -4.69985E-05 | -8.18509E-06 | 4.46999E-07 | -8.5167E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.68 | mm | 0.0267 | printed | TABLE-US-00012 or the text next to it |
| f_2 | focal length | position 2 | 16.98 | mm | 0.0679 | printed | TABLE-US-00012 or the text next to it |
| f_3 | focal length | position 3 | 45.16 | mm | 0.181 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
