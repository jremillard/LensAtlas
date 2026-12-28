# Zoom lens, 14 elements, 24.72 to 67.9 mm, f/4.12

- lens: US11269165B2/example-1
- source: US11269165B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.72 to 67.9
- f_number: 4.12
- half_field_deg: 41.5 to 17.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and imaging apparatus having the
same". It has 14 elements and 3 aspheric surfaces. The focal length is 24.72 to 67.9 mm at f/4.12,
with a half field of 41.5 to 17.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d9 | d19 | d21 | d23 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 24.72 | 4.12 | 41.5 | 0.7 | 13.47 | 2.5 | 13.15 | 0.8 | 12.5 |
| 2 | 44.11 | 4.12 | 26.13 | 10.38 | 4.16 | 3.82 | 11.84 | 8.42 | 17.92 |
| 3 | 67.9 | 4.12 | 17.3 | 25.91 | 1.83 | 2.5 | 13.15 | 14.52 | 24.86 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.653 | 6.43 | 1.55032 / 75.5 | element 1 |
| 2 | 1155.076 | d2 | air |  |
| 3 | 32.781 | 1.1 | 1.83481 / 42.7 | element 2 |
| 4 | 15.055 | 8.37 | air |  |
| 5 | -62.356 | 0.9 | 1.55032 / 75.5 | element 3 |
| 6 | 16.818 | 4.18 | 1.85478 / 24.8 | element 4 |
| 7 | 83.016 | 3.8 | air |  |
| 8 | -24.903 | 1 | 2.0509 / 26.9 | element 5 |
| 9 | -42.546 | d9 | air |  |
| 10 | infinity | 0.5 | air | stop |
| 11 | 26.766 | 3.17 | 1.6968 / 55.5 | element 6 |
| 12 | -180.403 | 5.17 | air |  |
| 13 | -18.532 | 0.8 | 1.65412 / 39.7 | element 7 |
| 14 | -79.1 | 1.04 | air |  |
| 15 | 27.363 | 6.02 | 1.497 / 81.5 | element 8 |
| 16 | -24.45 | 0.3 | air |  |
| 17 | 50.011 | 5.22 | 1.61881 / 63.9 | element 9, asphere |
| 18 | -16.901 | 0.8 | 2.001 / 29.1 | element 10 |
| 19 | -27.558 | d19 | air |  |
| 20 | 38.596 | 0.7 | 1.83481 / 42.7 | element 11 |
| 21 | 18.701 | d21 | air |  |
| 22 | -18.185 | 1.8 | 1.58313 / 59.4 | element 12, asphere |
| 23 | -58.608 | d23 | air | asphere |
| 24 | 317.669 | 5.49 | 1.92286 / 20.9 | element 13 |
| 25 | -45.002 | 1.6 | 1.83481 / 42.7 | element 14 |
| 26 | -107.742 | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 17 | 0 | -4.77064E-05 | -7.03387E-08 | 9.45719E-11 | -9.33095E-13 | -4.59154E-15 |
| 22 | 0 | 1.90579E-05 | -1.16385E-07 | 1.83169E-09 | -1.03752E-11 | -2.09143E-14 |
| 23 | 0 | 3.85448E-06 | -1.22574E-07 | 1.15603E-09 | -7.76835E-12 | 1.22075E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.72 | mm | 0.0989 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 12.5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.5 deg, position 1 | 19.69 | mm | 0.394 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 44.11 | mm | 0.176 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 17.92 | mm | 0.0717 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 26.13 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 67.9 | mm | 0.272 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 24.86 | mm | 0.0994 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 17.3 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, conic
  constants.
