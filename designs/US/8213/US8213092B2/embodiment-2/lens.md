# Zoom lens, 8 elements, 4.63 to 34.8 mm, f/2.28 to 7

- lens: US8213092B2/embodiment-2
- source: US8213092B2
- example: Numerical Embodiment 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.63 to 34.8
- f_number: 2.28 to 7
- half_field_deg: 35.48 to 6.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 8 elements and 4 aspheric surfaces. The focal length is 4.63 to 34.8 mm
at f/2.28 to 7, with a half field of 35.48 to 6.35 degrees. The table gives 3 positions.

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
| 1 | 4.63 | 2.28 | 35.48 | 29.74 | 2.29 | 3.05 | 2.01 |
| 2 | 17.81 | 4.07 | 12.27 | 3.84 | 6.66 | 9.33 | 6.27 |
| 3 | 34.8 | 7 | 6.35 | 1.1 | 10.68 | 22.6 | 3.91 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -118.886 | 1 | 1.80604 / 40.8 | element 1, asphere |
| 2 | 7.076 | 2.8 | air | asphere |
| 3 | 12.685 | 1.8 | 1.92286 / 18.9 | element 2 |
| 4 | 24.113 | d4 | air |  |
| 5 | infinity | -0.6 | air | stop |
| 6 | 9.879 | 2.5 | 1.84862 / 40 | element 3, asphere |
| 7 | 198.174 | 0.38 | air | asphere |
| 8 | 8.427 | 2.4 | 1.71999 / 50.2 | element 4 |
| 9 | -12.929 | 0.9 | 2.0033 / 28.3 | element 5 |
| 10 | 6.021 | 1.3 | air |  |
| 11 | 19.416 | 1.4 | 1.7725 / 49.6 | element 6 |
| 12 | -17.011 | 0 | air |  |
| 13 | infinity | d13 | air |  |
| 14 | -21.922 | 0.65 | 1.883 / 40.8 | element 7 |
| 15 | 124.435 | 0.2 | air |  |
| 16 | infinity | d16 | air |  |
| 17 | 15.316 | 2 | 1.7725 / 49.6 | element 8 |
| 18 | -135.554 | d18 | air |  |
| 19 | infinity | 1.3 | 1.51633 / 64.1 |  |
| 20 | infinity | 0.64 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 54.307 | 2.85728E-05 | -7.75299E-07 | 1.27376E-08 | -5.7523E-11 |
| 2 | -1.4024 | 3.28733E-04 | -2.18746E-06 | 3.99269E-08 | -5.53763E-11 |
| 6 | 0.0647004 | -6.81213E-05 | -6.5924E-08 | -4.99637E-08 | -1.12981E-09 |
| 7 | -1616.48 | -2.27104E-05 | -1.12663E-06 | -4.72041E-09 | -3.26813E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.63 | mm | 0.0185 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.64 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 35.48 deg, position 1 | 3.3 | mm | 0.066 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 17.81 | mm | 0.0712 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.64 | mm | 0.0089 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 12.27 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 34.8 | mm | 0.139 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.64 | mm | 0.0174 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.35 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `bf_1` (calculated 0.652166), `bf_2` (calculated 0.673145), `bf_3` (calculated
  0.721804): printed BF 0.64 is a fixed nominal value for all positions; the paraxial focus of the
  rounded table differs slightly.
- **Doubtful values** `ih_1` (calculated 2.82193), `ih_2` (calculated 3.7795): the printed height is
  that without distortion.
