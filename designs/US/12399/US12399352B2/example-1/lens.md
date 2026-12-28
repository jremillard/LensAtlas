# Zoom lens, 13 elements, 18.5 to 53.01 mm, f/4.11 to 6.48

- lens: US12399352B2/example-1
- source: US12399352B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 53.01
- f_number: 4.11 to 6.48
- half_field_deg: 49.17 to 22.02
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image-capturing apparatus". It
has 13 elements and 2 aspheric surfaces. The focal length is 18.5 to 53.01 mm at f/4.11 to 6.48,
with a half field of 49.17 to 22.02 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d10 | d19 | d21 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 18.5 | 4.11 | 49.17 | 0.63 | 27.81 | 3.73 | 4.59 | 5.64 | 19.52 |
| 2 | 32.06 | 5.27 | 34.18 | 10.4 | 11.33 | 2.78 | 5.54 | 22.49 | 17.08 |
| 3 | 53.01 | 6.48 | 22.02 | 25.55 | 1.63 | 1.22 | 7.1 | 34.09 | 24.9 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.219 | 4.71 | 1.62299 / 58.1 | element 1 |
| 2 | 282.412 | d2 | air |  |
| 3 | 140.41 | 1.5 | 1.8707 / 40.7 | element 2 |
| 4 | 17.508 | 4.66 | air |  |
| 5 | 43.349 | 1.3 | 1.7725 / 49.6 | element 3 |
| 6 | 20.537 | 6.65 | air |  |
| 7 | -37.386 | 1.2 | 1.497 / 81.6 | element 4 |
| 8 | 53.63 | 0.25 | air |  |
| 9 | 35.855 | 5.36 | 1.91082 / 35.3 | element 5 |
| 10 | -78.718 | d10 | air |  |
| 11 | -196.351 | 2.9 | 1.59282 / 68.6 | element 6 |
| 12 | -46.465 | 2.94 | air |  |
| 13 | infinity | 0.99 | air | stop |
| 14 | 32.882 | 3.59 | 1.55032 / 75.5 | element 7 |
| 15 | -17.323 | 1 | 1.8042 / 46.5 | element 8 |
| 16 | -61.956 | 3.37 | air |  |
| 17 | 28.359 | 1 | 1.8707 / 40.7 | element 9 |
| 18 | 13.927 | 6.28 | 1.5941 / 60.5 | element 10 |
| 19 | -42.827 | d19 | air |  |
| 20 | 31.004 | 1.2 | 1.8707 / 40.7 | element 11 |
| 21 | 15.532 | d21 | air |  |
| 22 | -48.387 | 2.5 | 1.5311 / 55.9 | element 12, asphere |
| 23 | -48.784 | d23 | air | asphere |
| 24 | -64.185 | 4.54 | 1.51742 / 52.2 | element 13 |
| 25 | -34.142 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 22 | 0 | 1.7082E-05 | 1.17704E-06 | -1.93813E-08 | 1.18524E-10 |
| 23 | 0 | 2.23932E-05 | 7.39253E-07 | -9.96858E-09 | 4.35328E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 19.52 | mm | 0.0781 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 49.17 deg, position 1 | 18.5 | mm | 0.37 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 32.06 | mm | 0.128 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 17.08 | mm | 0.0683 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 53.01 | mm | 0.212 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 24.9 | mm | 0.0996 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
