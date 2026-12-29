# Zoom lens, 10 elements, 4.09 to 19.51 mm, f/3.6 to 5.78

- lens: US10126523B2/embodiment-2
- source: US10126523B2
- example: Embodiment 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.09 to 19.51
- f_number: 3.6 to 5.78
- half_field_deg: 36.2 to 8.74
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 10 elements and 7 aspheric surfaces. The focal length is 4.09 to 19.51 mm at f/3.6
to 5.78. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d18 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.09 | 3.6 | 36.2 | 0.1 | 3.94 | 4.5 | 2.96 | 1.98 |
| 2 | 9.22 | 4.84 | 18 | 2.23 | 1.82 | 2.2 | 2.35 | 4.88 |
| 3 | 19.51 | 5.78 | 8.74 | 4.36 | 0.1 | 0.1 | 1.17 | 7.75 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -149.866 | 0.3 | 2.00069 / 25.5 | element 1 |
| 2 | 17.285 | 0.58 | air |  |
| 3 | infinity | 6.2 | 2.001 / 29.1 |  |
| 4 | infinity | 0.1 | air |  |
| 5 | 6.688 | 1.52 | 1.59201 / 67 | element 2, asphere |
| 6 | -10.425 | d6 | air | asphere |
| 7 | -28.489 | 0.3 | 1.80139 / 45.5 | element 3, asphere |
| 8 | 5.027 | 0.54 | air | asphere |
| 9 | -9.631 | 0.3 | 1.8061 / 40.9 | element 4 |
| 10 | 5.38 | 0.82 | 1.95906 / 17.5 | element 5 |
| 11 | 31.667 | d11 | air |  |
| 12 | 4.242 | 0.8 | 1.4971 / 81.6 | element 6, asphere |
| 13 | 25.217 | 0.13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 9.096 | 2.1 | 1.61881 / 63.9 | element 7, asphere |
| 16 | -3.921 | 0.1 | air |  |
| 17 | -3.72 | 0.3 | 1.95906 / 17.5 | element 8 |
| 18 | -5.037 | d18 | air |  |
| 19 | -43.062 | 1.3 | 1.80809 / 22.8 | element 9 |
| 20 | -5.633 | 0.1 | air |  |
| 21 | -7.406 | 0.3 | 1.9027 / 31 | element 10 |
| 22 | 6.553 | d22 | air | asphere |
| 23 | infinity | 0.25 | 1.51633 / 64.1 |  |
| 24 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | -4.08282E-04 | -4.13059E-07 | 0 |
| 6 | 0 | 6.27962E-04 | -1.67401E-06 | 0 |
| 7 | 0 | -7.69901E-05 | 0 | 0 |
| 8 | 0 | -7.8291E-04 | 0 | 0 |
| 12 | 0 | -2.41136E-03 | -8.84533E-05 | 0 |
| 15 | 0 | -2.14344E-03 | 2.10727E-06 | 0 |
| 22 | 0 | 3.07832E-03 | 1.08571E-04 | 2.18915E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.09 | mm | 0.0164 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 2.65 | mm | 0.0106 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 9.22 | mm | 0.0369 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.55 | mm | 0.0222 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 19.51 | mm | 0.078 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 8.42 | mm | 0.0337 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to these angles.
