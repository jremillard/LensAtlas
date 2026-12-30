# Zoom lens, 11 elements, 1 to 5.4 mm, f/1.85 to 2.54

- lens: US7463427B2/embodiment-1
- source: US7463427B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 5.4
- f_number: 1.85 to 2.54
- half_field_deg: 39 to 7.14
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image pickup apparatus". It has 11
elements and 3 aspheric surfaces. The focal length is 1 to 5.4 mm at f/1.85 to 2.54, with a half
field of 39 to 7.14 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d14 | d17 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 39 | 0.156 | 2.78 | 1.25 | 2.231 |
| 2 | 3.42 | 2.2 | 11.3 | 2.108 | 0.829 | 0.597 | 2.884 |
| 3 | 5.4 | 2.54 | 7.14 | 2.677 | 0.26 | 0.898 | 2.583 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -20.136 | 0.313 | 1.883 / 40.8 | element 1 |
| 2 | 6.978 | 0.587 | air |  |
| 3 | infinity | 2.577 | 1.83481 / 42.7 | element 2 |
| 4 | -6.794 | 0.078 | air |  |
| 5 | 9.228 | 0.215 | 1.92286 / 20.9 | element 3 |
| 6 | 3.996 | 0.785 | 1.5168 / 64.2 | element 4 |
| 7 | 59.327 | 0.078 | air |  |
| 8 | 3.907 | 0.625 | 1.83481 / 42.7 | element 5 |
| 9 | 68.355 | d9 | air |  |
| 10 | 8.681 | 0.176 | 1.883 / 40.8 | element 6 |
| 11 | 1.765 | 0.489 | air |  |
| 12 | -1.856 | 0.156 | 1.883 / 40.8 | element 7 |
| 13 | 1.728 | 0.479 | 1.92286 / 20.9 | element 8 |
| 14 | -9.711 | d14 | air |  |
| 15 | infinity | 0.692 | air | stop |
| 16 | 2.762 | 0.794 | 1.5168 / 64.2 | element 9, asphere |
| 17 | -21.701 | d17 | air | asphere |
| 18 | 2.823 | 0.156 | 1.92286 / 20.9 | element 10 |
| 19 | 1.698 | 1.11 | 1.5168 / 64.2 | element 11 |
| 20 | -3.111 | d20 | air | asphere |
| 21 | infinity | 0.809 | 1.5168 / 64.2 |  |
| 22 | infinity | 0.313 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 16 | 0 | -7.793E-03 | -8.078E-03 | -8.211E-04 |
| 17 | 0 | 6.459E-03 | -8.733E-03 | -8.647E-04 |
| 20 | 0 | 1.245E-02 | 8.698E-04 | -8.647E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 3.42 | mm | 0.0137 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 5.4 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
