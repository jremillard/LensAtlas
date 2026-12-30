# Zoom lens, 6 elements, 2.88 to 9.95 mm, f/1.35 to 3.01

- lens: US7167318B2/embodiment-1
- source: US7167318B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 2.88 to 9.95
- f_number: 1.35 to 3.01
- half_field_deg: 64.5 to 17.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujinon Corporation from the patent "Zoom optical system". It has 6 elements and 2
aspheric surfaces. The focal length is 2.88 to 9.95 mm at f/1.35 to 3.01, with a half field of 64.5
to 17.5 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d7 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 2.88 | 1.35 | 64.5 | 10.8 | 9.65 | 1 | 3.863475 |
| 2 | 9.95 | 3.01 | 17.5 | 1.59 | 0.5 | 10.15 | 3.878084 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.3451 | 0.8 | 1.804 / 46.6 | element 1 |
| 2 | 6.0668 | 4.12 | air |  |
| 3 | -17.4277 | 0.7 | 1.7725 / 49.6 | element 2 |
| 4 | 19.5461 | 0.8 | air |  |
| 5 | 16.7653 | 2.2 | 1.84666 / 23.8 | element 3 |
| 6 | -584.5234 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 7.4627 | 4.68 | 1.6935 / 53.2 | element 4, asphere |
| 9 | -31.7372 | 0.86 | air | asphere |
| 10 | 14.1313 | 0.65 | 1.92286 / 18.9 | element 5 |
| 11 | 5.9827 | 0.89 | air |  |
| 12 | 10.3454 | 2.86 | 1.62299 / 58.2 | element 6 |
| 13 | -24.8939 | d13 | air |  |
| 14 | infinity | 4 | 1.51633 / 64.1 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 8 | 0.08925 | 3E-04 | -5.47E-04 | 8.16E-05 | -9.83E-06 | -9.3E-07 | -3.85E-08 | 6.43E-08 |
| 9 | -3.3457779 | 2.26E-04 | 6.53E-05 | 2.68E-05 | 1.45E-05 | -7.78E-06 | 1.26E-06 | -6.49E-08 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 8 | -6.24E-09 | -1.33E-10 | -1.7E-11 | 2.62E-12 | 7.32E-13 | -1.59E-13 | 3.37E-15 |
| 9 | -1.36E-10 | -4.86E-11 | -6.64E-12 | 1.18E-12 | 2.25E-12 | -5.26E-13 | 3.38E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.88 | mm | 0.0115 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 9.95 | mm | 0.0398 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
