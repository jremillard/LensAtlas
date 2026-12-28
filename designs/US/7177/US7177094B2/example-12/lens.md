# Zoom lens, 9 elements, 3.257 to 9.747 mm, f/2.52 to 4.3

- lens: US7177094B2/example-12
- source: US7177094B2
- example: Example 12, TABLE-US-00023 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.257 to 9.747
- f_number: 2.52 to 4.3
- half_field_deg: 32.7 to 11.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens, and electronic imaging system using
the same". It has 9 elements and 3 aspheric surfaces. The focal length is 3.257 to 9.747 mm at
f/2.52 to 4.3, with a half field of 32.7 to 11.3 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d14 | d16 |
|---|---|---|---|---|---|---|
| 1 | 3.25717 | 2.5244 | 32.7 | 9.37157 | 1.10006 | 3.67578 |
| 2 | 5.63806 | 3.3633 | 19.4 | 4.85881 | 8.11201 | 1.18818 |
| 3 | 9.74723 | 4.2965 | 11.3 | 0.89899 | 1.30017 | 11.94819 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.6487 | 0.7 | 1.7725 / 49.6 | element 1 |
| 2 | 4.881 | 1.55 | air | asphere |
| 3 | infinity | 6.8 | 1.7725 / 49.6 |  |
| 4 | infinity | 0.15 | air |  |
| 5 | -170.6138 | 0.7 | 1.7725 / 49.6 | element 2 |
| 6 | 6.6934 | 0.5 | air |  |
| 7 | 6.6793 | 1.25 | 1.84666 / 23.78 | element 3 |
| 8 | 13.3262 | d8 | air |  |
| 9 | infinity | 0 | air | stop |
| 10 | 3.9559 | 1.8 | 1.7432 / 49.34 | element 4, asphere |
| 11 | 9.5 | 0.7 | 1.84666 / 23.78 | element 5 |
| 12 | 3.5668 | 0.5 | air |  |
| 13 | 7.5793 | 1.65 | 1.72916 / 54.68 | element 6 |
| 14 | -14.4945 | d14 | air |  |
| 15 | 9.1093 | 1 | 1.48749 / 70.23 | element 7 |
| 16 | 13.6404 | d16 | air |  |
| 17 | 146.0359 | 0.7 | 1.84666 / 23.78 | element 8 |
| 18 | 9 | 1.45 | 1.7432 / 49.34 | element 9 |
| 19 | -22.2698 | 0.7 | air | asphere |
| 20 | infinity | 0.6 | 1.51633 / 64.14 |  |
| 21 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -7.636E-05 | -3.2706E-05 | 4.2217E-07 |
| 10 | 0 | -9.5407E-04 | -1.7864E-05 | -3.9103E-06 |
| 19 | 0 | 2.5017E-05 | 5.7463E-04 | -6.4941E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.25717 | mm | 0.013 | printed | TABLE-US-00023 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 32.7 deg, position 1 | 1.98 | mm | 0.0396 | printed | TABLE-US-00023 or the text next to it |
| f_2 | focal length | position 2 | 5.63806 | mm | 0.0226 | printed | TABLE-US-00023 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 19.4 deg, position 2 | 1.98 | mm | 0.0396 | printed | TABLE-US-00023 or the text next to it |
| f_3 | focal length | position 3 | 9.74723 | mm | 0.039 | printed | TABLE-US-00023 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.3 deg, position 3 | 1.98 | mm | 0.0396 | printed | TABLE-US-00023 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
