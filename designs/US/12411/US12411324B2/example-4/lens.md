# Zoom lens, 16 elements, 10.5 to 19.69 mm, f/4.12

- lens: US12411324B2/example-4
- source: US12411324B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.5 to 19.69
- f_number: 4.12
- half_field_deg: 61.7 to 47.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and imaging apparatus including the
same". It has 16 elements and 5 aspheric surfaces. The focal length is 10.5 to 19.69 mm at f/4.12,
with a half field of 61.7 to 47.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d10 | d11 | d17 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 10.5 | 4.12 | 61.7 | 19.92 | 1.3 | 3.29 | 8.15 |
| 2 | 14.59 | 4.12 | 55.21 | 9.22 | 1.74 | 2.85 | 15.99 |
| 3 | 19.69 | 4.12 | 47.7 | 2.25 | 1.92 | 2.67 | 25.72 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.725 | 3.5 | 1.58313 / 59.4 | element 1, asphere |
| 2 | 16.247 | 8 | air | asphere |
| 3 | 47.182 | 2.3 | 1.8515 / 40.8 | element 2 |
| 4 | 16.606 | 13.49 | air |  |
| 5 | -27.537 | 2.3 | 1.43875 / 94.7 | element 3, asphere |
| 6 | 48.093 | 1.58 | air | asphere |
| 7 | 31.644 | 5.3 | 1.738 / 32.3 | element 4 |
| 8 | -46 | 0.4 | air |  |
| 9 | -38 | 1.2 | 1.804 / 46.5 | element 5 |
| 10 | -176.688 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 20.075 | 1 | 1.92286 / 18.9 | element 6 |
| 13 | 11.75 | 4.8 | 1.66672 / 48.3 | element 7 |
| 14 | -366.339 | 0.52 | air |  |
| 15 | -54.856 | 1 | 1.8707 / 40.7 | element 8 |
| 16 | 12.212 | 4.92 | 1.84666 / 23.9 | element 9 |
| 17 | -93.053 | d17 | air |  |
| 18 | 16.685 | 1.2 | 1.91082 / 35.3 | element 10 |
| 19 | 12.147 | 7.91 | 1.497 / 81.5 | element 11 |
| 20 | -19.012 | 0.2 | air |  |
| 21 | -28.442 | 1.1 | 1.90043 / 37.4 | element 12 |
| 22 | 174.067 | 0.2 | air |  |
| 23 | 18.819 | 1.5 | 1.95375 / 32.3 | element 13 |
| 24 | 11.822 | 9.62 | 1.497 / 81.5 | element 14 |
| 25 | -29.854 | 1 | air |  |
| 26 | -20.39 | 1.5 | 1.854 / 40.4 | element 15 |
| 27 | -55 | d27 | air | asphere |
| 28 | 277.215 | 3.5 | 1.84666 / 23.9 | element 16 |
| 29 | -157.1 | 13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 2.73444E-06 | -2.04458E-10 | -1.1071E-12 | 8.13351E-16 | 0 |
| 2 | -1.08469 | 5.05865E-06 | -4.69295E-09 | 1.90605E-13 | -1.15249E-13 | 1.09903E-16 |
| 5 | 1.07137 | 5.9554E-05 | -1.59697E-07 | 1.46894E-10 | 0 | 0 |
| 6 | 3.15076 | 6.00822E-05 | -1.25125E-07 | -9.05637E-10 | 3.54713E-12 | 0 |
| 27 | 0 | 3.81421E-05 | 6.96414E-08 | -6.50446E-10 | 8.82367E-14 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.5 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13 | mm | 0.052 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 61.7 deg, position 1 | 19.5 | mm | 0.39 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 14.59 | mm | 0.0584 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 13 | mm | 0.052 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 55.21 deg, position 2 | 21 | mm | 0.42 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 19.69 | mm | 0.0788 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 13 | mm | 0.052 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 47.7 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 17.8682), `ih_2` (calculated 20.4581): the printed height
  is that without distortion.
