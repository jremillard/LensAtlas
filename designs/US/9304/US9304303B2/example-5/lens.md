# Zoom lens, 15 elements, 5.08 to 96.2 mm, f/3.1 to 5.7

- lens: US9304303B2/example-5
- source: US9304303B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.08 to 96.2
- f_number: 3.1 to 5.7
- half_field_deg: 38.2 to 2.38
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by KONICA MINOLTA, INC. from the patent "Zoom lens system, imaging optical device, and
digital apparatus". It has 15 elements and 3 aspheric surfaces. The focal length is 5.08 to 96.2 mm
at f/3.1 to 5.7, with a half field of 38.2 to 2.38 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d20 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.08 | 3.1 | 38.2 | 0.6 | 16.559 | 4.694 | 4.75 | 2.532207 |
| 2 | 22.1 | 4.98 | 10.25 | 11.747 | 6.152 | 8.342 | 15.075 | 2.530067 |
| 3 | 96.2 | 5.7 | 2.38 | 22.737 | 0.1 | 10.12 | 19.581 | 2.519648 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.241 | 0.8 | 1.90366 / 31.32 | element 1 |
| 2 | 20.837 | 3.695 | 1.497 / 81.61 | element 2 |
| 3 | 14579.385 | 0.1 | air |  |
| 4 | 22.429 | 2.802 | 1.7725 / 49.62 | element 3 |
| 5 | 163.545 | d5 | air |  |
| 6 | 53.461 | 0.6 | 1.91082 / 35.25 | element 4 |
| 7 | 8.109 | 3.623 | air |  |
| 8 | -8.308 | 0.5 | 1.883 / 40.8 | element 5 |
| 9 | 10.928 | 0.01 | 1.514 / 42.83 | element 6 |
| 10 | 10.928 | 1.452 | 1.94595 / 17.98 | element 7 |
| 11 | -33.933 | d11 | air |  |
| 12 | infinity | 0.4 | air | stop |
| 13 | 6.352 | 1.969 | 1.76802 / 49.24 | element 8, asphere |
| 14 | 31.977 | 0.01 | 1.514 / 42.83 | element 9 |
| 15 | 31.977 | 0.5 | 1.80518 / 25.46 | element 10 |
| 16 | 6.893 | 0.01 | 1.514 / 42.83 | element 11 |
| 17 | 6.893 | 2.298 | 1.65844 / 50.85 | element 12 |
| 18 | 14.35 | 1.676 | air |  |
| 19 | 53.489 | 1 | 1.53048 / 55.72 | element 13, asphere |
| 20 | -132.762 | d20 | air | asphere |
| 21 | 10.338 | 2.318 | 1.58913 / 61.25 | element 14 |
| 22 | -30.041 | 0.4 | 1.8061 / 33.27 | element 15 |
| 23 | 27.344 | d23 | air |  |
| 24 | infinity | 0.6 | 1.5168 / 64.2 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0.0192 | -1.2328129E-04 | -6.1500027E-06 | 4.5743699E-07 | -1.4914037E-08 |
| 19 | 0 | -1.5593265E-03 | 5.0232743E-05 | -1.1634268E-05 | 5.1061706E-07 |
| 20 | 0 | -3.4648925E-04 | 7.5190352E-05 | -9.6402037E-06 | 5.3028998E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.08 | mm | 0.0203 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 2.53 | mm | 0.0101 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 22.1 | mm | 0.0884 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 2.53 | mm | 0.0111 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 96.2 | mm | 0.385 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 2.52 | mm | 0.0481 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
