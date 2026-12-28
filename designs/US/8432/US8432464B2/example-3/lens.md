# Zoom lens, 13 elements, 5.12 to 48.95 mm, f/3.9 to 6.8

- lens: US8432464B2/example-3
- source: US8432464B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.12 to 48.95
- f_number: 3.9 to 6.8
- half_field_deg: 40.73 to 4.17
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system for image pickup apparatus".
It has 13 elements and 8 aspheric surfaces. The focal length is 5.12 to 48.95 mm at f/3.9 to 6.8,
with a half field of 40.73 to 4.17 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d13 | d16 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 5.12 | 3.9 | 40.725 | 1 | 15.11 | 6.74 | 3.97 |
| 2 | 15.41 | 5.98 | 13.14 | 9.49 | 6.61 | 3.21 | 7.59 |
| 3 | 48.95 | 6.8 | 4.175 | 15.61 | 0.5 | 2.61 | 8.14 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 107.329 | 0.5 | 2.00069 / 25.46 | element 1 |
| 2 | 14.826 | 2.6 | air |  |
| 3 | infinity | 12 | 1.90366 / 31.32 |  |
| 4 | infinity | 0.21 | air |  |
| 5 | -449.056 | 1.55 | 1.7432 / 49.34 | element 2, asphere |
| 6 | -22.336 | 0.2 | air | asphere |
| 7 | 14.704 | 2.87 | 1.497 / 81.54 | element 3, asphere |
| 8 | -44.795 | d8 | air |  |
| 9 | -8.069 | 0.3 | 1.902 / 25.1 | element 4, asphere |
| 10 | 9.666 | 0.5 | air | asphere |
| 11 | 13.977 | 2.16 | 1.94595 / 17.98 | element 5 |
| 12 | -7.846 | 0.3 | 1.883 / 40.76 | element 6 |
| 13 | 14.431 | d13 | air |  |
| 14 | 10.137 | 1.59 | 1.61881 / 63.85 | element 7, asphere |
| 15 | -55.149 | 0.2 | air | asphere |
| 16 | infinity | d16 | air | stop |
| 17 | 13.351 | 3.35 | 1.497 / 81.54 | element 8, asphere |
| 18 | -5.277 | 0.3 | 1.85026 / 32.27 | element 9 |
| 19 | -8.601 | d19 | air |  |
| 20 | -130.342 | 0.3 | 2.00069 / 25.46 | element 10 |
| 21 | 3.992 | 2.56 | 1.51633 / 64.14 | element 11 |
| 22 | 16.428 | 5.2 | air |  |
| 23 | 19.267 | 0.3 | 1.788 / 47.37 | element 12 |
| 24 | 9.139 | 3.15 | 2.00069 / 25.46 | element 13 |
| 25 | -19.671 | 0.2 | air |  |
| 26 | infinity | 0.5 | 1.5488 / 67 |  |
| 27 | infinity | 0.5 | air |  |
| 28 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 29 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 5.04644E-06 | 6.41121E-08 | 1.4646E-09 | 4.38213E-11 |
| 6 | 0 | -4.03123E-06 | -3.70975E-08 | 7.18165E-10 | 5.94905E-11 |
| 7 | 0 | -2.30009E-05 | -1.89066E-07 | -2.83481E-12 | 0 |
| 9 | -1.391 | 6.24893E-04 | -8.62204E-06 | 5.61043E-07 | 0 |
| 10 | 0 | -1.13346E-06 | -6.89849E-06 | 1.62345E-06 | 0 |
| 14 | 1.954 | -4.17674E-04 | -9.5542E-06 | 2.86015E-07 | 0 |
| 15 | 20.082 | 5.90407E-06 | -6.3651E-06 | 5.36924E-07 | 0 |
| 17 | 0.57 | -2.75049E-04 | 2.77954E-06 | 3.64844E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.12 | mm | 0.0205 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 1.73 | mm | 0.00692 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.725 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 15.41 | mm | 0.0616 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 1.73 | mm | 0.00771 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 48.95 | mm | 0.196 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 1.73 | mm | 0.0245 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf_2` (calculated 1.68959): printed BF 1.72/1.73 is the table's fixed spacing
  in air; the paraxial focus of the printed rounded table differs by up to 0.08.
