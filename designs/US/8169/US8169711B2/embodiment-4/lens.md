# Zoom lens, 12 elements, 4.41 to 82.24 mm, f/2.63 to 6.62

- lens: US8169711B2/embodiment-4
- source: US8169711B2
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 6
- object: infinity
- focal_length_mm: 4.41 to 82.24
- f_number: 2.63 to 6.62
- half_field_deg: 38.35 to 19.18
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 12 elements and 2 aspheric surfaces. The focal length is 4.41 to 82.24 mm at
f/2.63 to 6.62, with a half field of 38.35 to 19.18 degrees. The table gives 6 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d15 | d22 | d24 | d26 | d28 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.41 | 2.63 | 38.35 | 0.7 | 37.93 | 14.23 | 2.36 | 3.95 | 8.46 | 0.991808 |
| 2 | 13.71 | 4.8 | 19.175 | 27.91 | 15.77 | 4.71 | 2.08 | 9.58 | 14.94 | 0.992795 |
| 3 | 179.98 | 8.46 | 19.175 | 110.83 | 1.4 | 1.41 | 18.57 | 27.53 | 6.73 | 0.983219 |
| 4 | 5.81 | 3.16 | 38.35 | 4.81 | 31.21 | 10.64 | 1.64 | 6.71 | 9.22 | 0.992676 |
| 5 | 35.23 | 5.9 | 19.175 | 63.99 | 5.74 | 3.98 | 5.9 | 8.8 | 22.52 | 0.999492 |
| 6 | 82.24 | 6.62 | 19.175 | 94.03 | 2.03 | 3.15 | 12.7 | 12.08 | 21.97 | 1.011513 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 307.978 | 1.7 | 1.8061 / 33.3 | element 1 |
| 2 | 85.602 | 3.8 | 1.497 / 81.5 | element 2 |
| 3 | -610.374 | 0.2 | air |  |
| 4 | 75.989 | 3 | 1.7725 / 49.6 | element 3 |
| 5 | 228.098 | d5 | air |  |
| 6 | 28.794 | 1 | 1.883 / 40.8 | element 4 |
| 7 | 9.652 | 2.8 | air |  |
| 8 | 20.368 | 0.8 | 1.883 / 40.8 | element 5 |
| 9 | 13.623 | 3.5 | air |  |
| 10 | -34.305 | 0.7 | 1.883 / 40.8 | element 6 |
| 11 | 56.477 | 0.2 | air |  |
| 12 | 22.818 | 2.2 | 1.94595 / 18 | element 7 |
| 13 | 394.804 | d13 | air |  |
| 14 | infinity | 0 | air |  |
| 15 | infinity | d15 | air |  |
| 16 | 10.237 | 3 | 1.58313 / 59.4 | element 8, asphere |
| 17 | -79.569 | 1.82 | air | asphere |
| 18 | 31.41 | 0.7 | 1.84666 / 23.9 | element 9 |
| 19 | 11.348 | 0.9 | air |  |
| 20 | 35.371 | 2 | 1.48749 / 70.2 | element 10 |
| 21 | -19.032 | 0.3 | air |  |
| 22 | infinity | d22 | air |  |
| 23 | 18.619 | 1 | 1.48749 / 70.2 | element 11 |
| 24 | 10.303 | d24 | air |  |
| 25 | 14.182 | 2 | 1.48749 / 70.2 | element 12 |
| 26 | 32.84 | d26 | air |  |
| 27 | infinity | 1 | 1.51633 / 64.1 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 16 | -1.63057 | 7.79666E-05 | 1.05864E-08 | -1.53239E-09 |
| 17 | 25.2046 | 4.21229E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.41 | mm | 0.0176 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 10.12 | mm | 0.0405 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 13.71 | mm | 0.0548 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 16.6 | mm | 0.0664 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 179.98 | mm | 0.72 | printed | lens table of Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 8.39 | mm | 0.09 | printed | lens table of Embodiment 4 in text.md |
| f_4 | focal length | position 4 | 5.81 | mm | 0.0232 | printed | lens table of Embodiment 4 in text.md |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 10.88 | mm | 0.0435 | printed | lens table of Embodiment 4 in text.md |
| f_5 | focal length | position 5 | 35.23 | mm | 0.141 | printed | lens table of Embodiment 4 in text.md |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 24.18 | mm | 0.0967 | printed | lens table of Embodiment 4 in text.md |
| f_6 | focal length | position 6 | 82.24 | mm | 0.329 | printed | lens table of Embodiment 4 in text.md |
| bf_6 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 6 | 23.63 | mm | 0.0945 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
