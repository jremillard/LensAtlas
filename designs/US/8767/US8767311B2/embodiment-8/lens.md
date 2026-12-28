# Zoom lens, 7 elements, 3.95 to 10.86 mm, f/2.89 to 6.02

- lens: US8767311B2/embodiment-8
- source: US8767311B2
- example: Numerical Embodiment 8, TABLE-US-00030 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.95 to 10.86
- f_number: 2.89 to 6.02
- half_field_deg: 38.49 to 15.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens system and image pickup device having
the same". It has 7 elements and 8 aspheric surfaces. The focal length is 3.95 to 10.86 mm at f/2.89
to 6.02, with a half field of 38.49 to 15.1 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 3.95 | 2.89 | 38.49 | 6.18 | 0.5 | 1.63 | 0.13 |
| 2 | 6.6 | 4.29 | 24.28 | 3.59 | 2.33 | 0.75 | 1.76 |
| 3 | 10.86 | 6.02 | 15.095 | 0.45 | 3.88 | 0.46 | 3.65 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 15.585 | 0.7 | 1.864 / 40.58 | element 1, asphere |
| 3 | 4.443 | 1.55 | air | asphere |
| 4 | infinity | 5.9 | 1.883 / 40.76 |  |
| 5 | infinity | 0.1 | air |  |
| 6 | 7.056 | 0.77 | 2.0027 / 19.32 | element 2 |
| 7 | 8.202 | d7 | air |  |
| 8 | 3.647 | 1.27 | 1.497 / 81.54 | element 3, asphere |
| 9 | 13.889 | 0.15 | air | asphere |
| 10 | infinity | 0.15 | air | stop |
| 11 | 24.353 | 2 | 1.497 / 81.54 | element 4 |
| 12 | -5.948 | 0.1 | air |  |
| 13 | 35.719 | 2 | 1.76182 / 26.52 | element 5 |
| 14 | 5.339 | d14 | air |  |
| 15 | 13.282 | 2 | 1.497 / 81.54 | element 6, asphere |
| 16 | -3.692 | d16 | air | asphere |
| 17 | -3.474 | 0.5 | 1.6779 / 55.34 | element 7, asphere |
| 18 | 34.692 | d18 | air | asphere |
| 19 | infinity | 0.5 | air |  |
| 20 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -3.33095E-04 | 1.19653E-05 | 0 |
| 3 | 0 | -1.05386E-03 | 3.9591E-06 | -1.50081E-06 |
| 8 | 0 | 3.02633E-03 | 2.68826E-04 | 1.02771E-04 |
| 9 | 0 | 9.09002E-03 | 6.83074E-04 | 2.06543E-04 |
| 15 | 0 | -6.19167E-03 | 1.33195E-04 | -2.07936E-04 |
| 16 | 0 | 1E-03 | -5.21145E-04 | -4.85216E-05 |
| 17 | 0 | 7.04979E-03 | -9.32933E-04 | 1.7033E-05 |
| 18 | 0 | -2.52136E-05 | -4.06686E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.95 | mm | 0.0158 | printed | TABLE-US-00030 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.49 deg, position 1 | 2.9 | mm | 0.058 | printed | TABLE-US-00030 or the text next to it |
| f_2 | focal length | position 2 | 6.6 | mm | 0.051 | printed | TABLE-US-00030 or the text next to it |
| f_3 | focal length | position 3 | 10.86 | mm | 0.0434 | printed | TABLE-US-00030 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
