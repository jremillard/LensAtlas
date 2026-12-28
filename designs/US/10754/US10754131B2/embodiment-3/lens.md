# Zoom lens, 9 elements, 56.81 to 193.99 mm, f/4.08 to 6.49

- lens: US10754131B2/embodiment-3
- source: US10754131B2
- example: Numerical Embodiment 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 56.81 to 193.99
- f_number: 4.08 to 6.49
- half_field_deg: 13.52 to 4.03
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
9 elements and 4 aspheric surfaces. The focal length is 56.81 to 193.99 mm at f/4.08 to 6.49, with a
half field of 13.52 to 4.03 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d7 | d14 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 56.81 | 4.08 | 13.52 | 7.37 | 47.72 | 12.61 | 41.17 |
| 2 | 120 | 6.49 | 6.49 | 37.82 | 18.82 | 14.11 | 68.57 |
| 3 | 193.99 | 6.49 | 4.03 | 57.18 | 1.12 | 31.85 | 68.54 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.189 | 3.17 | 1.51633 / 64.1 | element 1 |
| 2 | 93.641 | 0.5 | air |  |
| 3 | 24.228 | 3.8 | 1.6308 / 23.9 | element 2, asphere |
| 4 | 19.092 | d4 | air | asphere |
| 5 | -50.329 | 0.8 | 1.6393 / 44.9 | element 3 |
| 6 | 29.007 | 2.47 | 1.85896 / 22.7 | element 4 |
| 7 | 65.284 | d7 | air |  |
| 8 | infinity | 2.06 | air |  |
| 9 | 26.399 | 6.74 | 1.43875 / 94.7 | element 5 |
| 10 | -43.395 | 1 | 2.00069 / 25.5 | element 6 |
| 11 | -75.016 | 6.77 | air |  |
| 12 | infinity | 8.16 | air | stop |
| 13 | 15.967 | 2.69 | 1.5311 / 55.9 | element 7, asphere |
| 14 | 20.358 | d14 | air | asphere |
| 15 | 62.339 | 2.34 | 1.54814 / 45.8 | element 8 |
| 16 | -30.778 | 1.94 | air |  |
| 17 | -28.49 | 0.7 | 1.72916 / 54.7 | element 9 |
| 18 | 48.998 | 1 | air |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | -8.96996E-06 | -3.38935E-09 | -3.62223E-11 | 4.21963E-14 | 4.48442E-17 |
| 4 | 0 | -1.50408E-05 | -1.42825E-08 | -1.19349E-10 | 1.98356E-13 | -4.94196E-16 |
| 13 | 0 | 3.42631E-05 | 2.75004E-07 | -1.2112E-09 | 1.52389E-11 | -1.40085E-14 |
| 14 | 0 | 7.05169E-05 | 4.49523E-07 | -1.85681E-09 | 2.99457E-11 | -4.20092E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 56.81 | mm | 0.227 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power | position 1 | 42.17 | mm | 0.169 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 13.52 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 120 | mm | 0.48 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power | position 2 | 69.57 | mm | 0.278 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.49 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 193.99 | mm | 0.776 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power | position 3 | 69.54 | mm | 0.278 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.03 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, aspheric
  terms.
- **Doubtful value** `ih_1` (calculated 13.1026): the printed height is that without distortion.
