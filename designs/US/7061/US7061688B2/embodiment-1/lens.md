# Zoom lens, 8 elements, 8.01 to 22.44 mm, f/3.6 to 5.68

- lens: US7061688B2/embodiment-1
- source: US7061688B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 8.01 to 22.44
- f_number: 3.6 to 5.68
- half_field_deg: 32.25 to 12.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujinon Corporation from the patent "Zoom lens with a vibration-proof function". It
has 8 elements and 2 aspheric surfaces. The focal length is 8.01 to 22.44 mm at f/3.6 to 5.68, with
a half field of 32.25 to 12.15 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d17 | d19 |
|---|---|---|---|---|---|---|
| 1 | 8.01 | 3.6 | 32.25 | 21.36 | 17.08 | 0.007108 |
| 2 | 22.44 | 5.68 | 12.15 | 3.19 | 33.24 | 0.015875 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.302 | 3.3 | 1.48749 / 70.4 | element 1 |
| 2 | -299.754 | 0.15 | air |  |
| 3 | 33.287 | 1 | 1.8348 / 42.7 | element 2 |
| 4 | 7.146 | 3.95 | air |  |
| 5 | -58.669 | 1 | 1.8348 / 42.7 | element 3 |
| 6 | 17.887 | 0.5 | air |  |
| 7 | 13.141 | 2.55 | 1.84665 / 23.8 | element 4 |
| 8 | 87.615 | d8 | air |  |
| 9 | infinity | 0.6 | air | stop |
| 10 | 10.032 | 2.4 | 1.816 / 46.6 | element 5 |
| 11 | -284.129 | 1.83 | air |  |
| 12 | -17.07 | 1.6 | 1.80517 / 25.4 | element 6 |
| 13 | 17.91 | 0.41 | air |  |
| 14 | 59.017 | 2.55 | 1.60969 / 57.7 | element 7, asphere |
| 15 | -22.201 | 0.3 | air | asphere |
| 16 | 24.376 | 2.2 | 1.5168 / 64.2 | element 8 |
| 17 | -43.523 | d17 | air |  |
| 18 | infinity | 1.1 | 1.5168 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 0.05322 | 2.52995E-04 | 1.57792E-05 | -1.34109E-07 | -5.63211E-10 |
| 15 | -0.36562 | 4.07598E-04 | 1.15722E-05 | 2.57739E-07 | 2.01375E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.01 | mm | 0.032 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 22.44 | mm | 0.0898 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
