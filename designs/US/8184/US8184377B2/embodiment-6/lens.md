# Zoom lens, 12 elements, 5.5 to 108.8 mm, f/2.87 to 5.21

- lens: US8184377B2/embodiment-6
- source: US8184377B2
- example: Numerical Embodiment 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 5.5 to 108.8
- f_number: 2.87 to 5.21
- half_field_deg: 36 to 2.02
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 12 elements and 3 aspheric surfaces. The focal length is 5.5 to 108.8 mm
at f/2.87 to 5.21, with a half field of 36 to 2.02 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d12 | d13 | d20 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.5 | 2.87 | 36 | 0.7 | 33.27 | 9.9 | 1.7 | 8.77 | 7.26 |
| 2 | 9.8 | 3.44 | 22.4 | 5.5 | 20.21 | 5.86 | 6.17 | 8.18 | 7.85 |
| 3 | 24.5 | 4.01 | 9.03 | 22.5 | 10.24 | 3.58 | 11.66 | 4.96 | 11.07 |
| 4 | 108.8 | 5.21 | 2.02 | 41 | 2.6 | 1.35 | 14.98 | 11.18 | 4.85 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 114.98 | 1.2 | 1.90366 / 31.3 | element 1 |
| 2 | 42.641 | 0.15 | air |  |
| 3 | 43.124 | 3.37 | 1.59282 / 68.6 | element 2 |
| 4 | -192.018 | 0.16 | air |  |
| 5 | 35.49 | 2.61 | 1.60311 / 60.6 | element 3 |
| 6 | 149.203 | d6 | air |  |
| 7 | 213.504 | 0.75 | 1.883 / 40.8 | element 4 |
| 8 | 8.812 | 4.04 | air |  |
| 9 | -21.897 | 0.65 | 1.713 / 53.9 | element 5 |
| 10 | 49.832 | 0.15 | air |  |
| 11 | 19.595 | 1.8 | 1.94595 / 18 | element 6 |
| 12 | 154.459 | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 11.364 | 2.98 | 1.58313 / 59.4 | element 7, asphere |
| 15 | -108.28 | 3.6 | air | asphere |
| 16 | 25.65 | 0.6 | 1.84666 / 23.9 | element 8 |
| 17 | 10.138 | 0.49 | air |  |
| 18 | 15.249 | 2.07 | 1.48749 / 70.2 | element 9 |
| 19 | -27.912 | 0.3 | air |  |
| 20 | infinity | d20 | air |  |
| 21 | 165.797 | 0.6 | 1.48749 / 70.2 | element 10 |
| 22 | 17.437 | d22 | air |  |
| 23 | 13.492 | 1.85 | 1.48749 / 70.2 | element 11 |
| 24 | -193.547 | d24 | air |  |
| 25 | -75.848 | 0.75 | 1.55332 / 71.7 | element 12, asphere |
| 26 | 55.219 | 1 | air |  |
| 27 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 28 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 14 | 0.67 | -1.05133E-04 | -6.34101E-07 | -1.04927E-08 |
| 15 | -10.0023 | 5.28572E-05 | 0 | 0 |
| 25 | -11060.5 | -3.0101E-04 | 5.4435E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.5 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 2.03 | mm | 0.00812 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.0 deg, position 1 | 3.49 | mm | 0.0698 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 9.8 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 2.03 | mm | 0.00812 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 24.5 | mm | 0.098 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 2.03 | mm | 0.0123 | printed | TABLE-US-00006 or the text next to it |
| f_4 | focal length | position 4 | 108.8 | mm | 0.435 | printed | TABLE-US-00006 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 2.03 | mm | 0.0544 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf_3` (calculated 2.05358): one BF (2.03) printed for all positions; the table
  gives 2.054.
