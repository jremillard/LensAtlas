# Zoom lens, 14 elements, 8.17 to 24.51 mm, f/4.08

- lens: US11221463B2/example-6
- source: US11221463B2
- example: Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.17 to 24.51
- f_number: 4.08
- half_field_deg: 57.2 to 23.29
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 14 elements and 8 aspheric surfaces. The focal length is 8.17 to 24.51 mm at f/4.08,
with a half field of 57.2 to 23.29 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d9 | d11 | d21 |
|---|---|---|---|---|---|---|
| 1 | 8.17 | 4.08 | 57.205 | 26.87 | 23.23 | 1 |
| 2 | 14.15 | 4.08 | 37.5 | 8.8 | 13.75 | 16.03 |
| 3 | 24.51 | 4.08 | 23.29 | 1.65 | 4.19 | 38.02 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 212.452 | 2.4 | 1.7725 / 49.6 | element 1 |
| 2 | 22.17 | 0.2 | air |  |
| 3 | 19.826 | 2 | 1.7432 / 49.34 | element 2, asphere |
| 4 | 11.685 | 13.3 | air | asphere |
| 5 | -54.599 | 1.8 | 1.437 / 95.1 | element 3 |
| 6 | 50.861 | 4.8 | 1.90043 / 37.37 | element 4 |
| 7 | -56.165 | 1.5 | air |  |
| 8 | -33.708 | 1 | 1.59522 / 67.74 | element 5 |
| 9 | 148.314 | d9 | air |  |
| 10 | 33.363 | 2.5 | 1.55332 / 71.68 | element 6, asphere |
| 11 | 429.831 | d11 | air | asphere |
| 12 | infinity | 1.3 | air | stop |
| 13 | 16.836 | 12.15 | 1.497 / 81.54 | element 7, asphere |
| 14 | -85.176 | 0.3 | air | asphere |
| 15 | 52.642 | 1.7 | 1.437 / 95.1 | element 8 |
| 16 | -36.823 | 1 | 1.816 / 46.62 | element 9 |
| 17 | 18.687 | 0.9 | air |  |
| 18 | 21.198 | 2.5 | 1.497 / 81.61 | element 10 |
| 19 | -19.375 | 0.9 | 1.816 / 46.62 | element 11 |
| 20 | 51.22 | 3.53 | 1.54072 / 47.23 | element 12 |
| 21 | -16.466 | d21 | air |  |
| 22 | 51.776 | 4 | 1.4971 / 81.56 | element 13, asphere |
| 23 | -38.376 | 0.94 | air | asphere |
| 24 | -75.943 | 1.5 | 2.001 / 29.13 | element 14 |
| 25 | 44368.709 | 16.51 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 2.00138E-05 | -1.07333E-07 | 1.35454E-10 | -3.01279E-13 |
| 4 | -0.787 | 1.61586E-06 | -7.85133E-08 | -3.61497E-10 | 7.87373E-13 |
| 10 | 0 | -7.50671E-06 | 9.04725E-08 | 0 | 0 |
| 11 | 0 | -1.4548E-07 | 9.2358E-08 | 0 | 0 |
| 13 | 0 | -2.91531E-06 | 2.76021E-08 | -1.2732E-12 | 0 |
| 14 | 0 | 6E-05 | 1.02479E-07 | 5.41004E-11 | 0 |
| 22 | 0 | 1.5229E-06 | 1.82822E-07 | 0 | 0 |
| 23 | 0 | 3E-05 | 1.81443E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.17 | mm | 0.0327 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 57.205 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 14.15 | mm | 0.0566 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 24.51 | mm | 0.098 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
