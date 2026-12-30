# Zoom lens, 8 elements, 5.6 to 16.8 mm, f/2.8 to 4.59

- lens: US7079328B2/embodiment-15
- source: US7079328B2
- example: Embodiment 15, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.6 to 16.8
- f_number: 2.8 to 4.59
- half_field_deg: 29.43 to 9.89
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Path-bending zoom optical system". It has 8
elements and 4 aspheric surfaces. The focal length is 5.6 to 16.8 mm at f/2.8 to 4.59, with a half
field of 29.43 to 9.89 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 5.6 | 2.8 | 29.435 | 12.4258 | 3 | 3.0558 |
| 2 | 9.699 | 3.699 | 17.105 | 6.9489 | 4.1809 | 7.3519 |
| 3 | 16.8 | 4.588 | 9.89 | 2 | 7.2377 | 9.2439 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.97 | 8.3 | 1.5091 / 56.2 | element 1, asphere |
| 2 | infinity | 0.9 | air |  |
| 3 | -7.37 | 2 | 1.4875 / 70.2 | element 2, asphere |
| 4 | 49.37 | d4 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 38.07 | 1.68 | 1.4875 / 70.2 | element 3, asphere |
| 7 | -9.39 | 2.25 | air |  |
| 8 | 20.5 | 2.39 | 1.4875 / 70.2 | element 4 |
| 9 | -8.65 | 0.1 | air |  |
| 10 | -19.81 | 1.83 | 1.4875 / 70.2 | element 5 |
| 11 | -6.7 | 1.1 | 1.7234 / 38 | element 6 |
| 12 | -11.2 | d12 | air |  |
| 13 | -242.43 | 1.3 | 1.7552 / 27.5 | element 7 |
| 14 | 4.89 | d14 | air |  |
| 15 | 14.89 | 2.3 | 1.5182 / 58.9 | element 8 |
| 16 | -8.1 | 0.58 | air | asphere |
| 17 | infinity | 1.2 | 1.5163 / 64.1 |  |
| 18 | infinity | 1.34 | 1.5477 / 62.8 |  |
| 19 | infinity | 0.3 | air |  |
| 20 | infinity | 0.75 | 1.5163 / 64.1 |  |
| 21 | infinity | 1.19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 4.3597E-04 | -1.6456E-06 | 1.0643E-08 |
| 3 | 0 | -2.6427E-04 | -1.8889E-07 | 1.8385E-07 |
| 6 | 0 | -7.6973E-04 | -3.9503E-07 | -3.2204E-07 |
| 16 | 0 | 7.2127E-04 | -1.1524E-05 | 1.7886E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.6 | mm | 0.051 | printed | lens table of Embodiment 15 in text.md |
| f_2 | focal length | position 2 | 9.699 | mm | 0.0388 | printed | lens table of Embodiment 15 in text.md |
| f_3 | focal length | position 3 | 16.8 | mm | 0.0672 | printed | lens table of Embodiment 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
