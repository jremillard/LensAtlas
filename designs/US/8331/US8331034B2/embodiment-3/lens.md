# Zoom lens, 12 elements, 5.15 to 103 mm, f/2.87 to 5.35

- lens: US8331034B2/embodiment-3
- source: US8331034B2
- example: Numerical Embodiment 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 5.15 to 103
- f_number: 2.87 to 5.35
- half_field_deg: 37.8 to 2.14
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
including the same". It has 12 elements and 3 aspheric surfaces. The focal length is 5.15 to 103 mm
at f/2.87 to 5.35, with a half field of 37.8 to 2.14 degrees. The table gives 4 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d18 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.15 | 2.87 | 37.8 | 0.78 | 34.34 | 10.03 | 2 | 4.2 | 7.38 |
| 2 | 8.79 | 3.38 | 24.7 | 6.11 | 21.31 | 6.37 | 1.79 | 6.1 | 10.22 |
| 3 | 23.03 | 3.85 | 9.53 | 25.69 | 7.83 | 5.76 | 2.68 | 5.91 | 15.8 |
| 4 | 103 | 5.35 | 2.14 | 48.39 | 1.87 | 1.4 | 7.04 | 14.77 | 8.09 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.086 | 1.6 | 1.90366 / 31.3 | element 1 |
| 2 | 39.847 | 3.67 | 1.59282 / 68.6 | element 2 |
| 3 | 418.743 | 0.18 | air |  |
| 4 | 45.41 | 2.94 | 1.60311 / 60.6 | element 3 |
| 5 | 366.835 | d5 | air |  |
| 6 | 86.051 | 1 | 1.883 / 40.8 | element 4 |
| 7 | 8.932 | 4.86 | air |  |
| 8 | -23.483 | 0.7 | 1.713 / 53.9 | element 5 |
| 9 | 79.273 | 0.16 | air |  |
| 10 | 20.553 | 2.14 | 1.94595 / 18 | element 6 |
| 11 | 91.399 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 9.821 | 2.95 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -100.82 | 2.81 | air | asphere |
| 15 | 21.92 | 0.7 | 1.84666 / 23.9 | element 8 |
| 16 | 8.977 | 0.65 | air |  |
| 17 | 18.44 | 2.03 | 1.48749 / 70.2 | element 9 |
| 18 | -21.144 | d18 | air |  |
| 19 | -213.307 | 0.7 | 1.48749 / 70.2 | element 10 |
| 20 | 21.591 | d20 | air |  |
| 21 | 15.322 | 1.65 | 1.48749 / 70.2 | element 11 |
| 22 | 137.623 | d22 | air |  |
| 23 | -362.086 | 0.8 | 1.55332 / 71.7 | element 12, asphere |
| 24 | 132.929 | 1 | air |  |
| 25 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 26 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | 0.527858 | -1.60043E-04 | -1.04638E-06 | -2.61534E-08 |
| 14 | -10.0023 | 5.73948E-05 | 0 | 0 |
| 23 | -264122 | -9.88034E-05 | 3.99352E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.15 | mm | 0.0206 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 2.03 | mm | 0.00812 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.8 deg, position 1 | 3.49 | mm | 0.0698 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 8.79 | mm | 0.0352 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 2.03 | mm | 0.00812 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 24.7 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 23.03 | mm | 0.0921 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 2.03 | mm | 0.0115 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 9.53 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00003 or the text next to it |
| f_4 | focal length | position 4 | 103 | mm | 0.412 | printed | TABLE-US-00003 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 2.03 | mm | 0.0515 | printed | TABLE-US-00003 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 2.14 deg, position 4 | 3.88 | mm | 0.0776 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `bf_1` (calculated 2.01985), `bf_2` (calculated 2.00724), `bf_3` (calculated
  2.00519): BF printed 2.03 for every position; paraxial focus of the 2-decimal spaces is 2.005 to
  2.02.
