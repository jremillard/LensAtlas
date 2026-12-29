# Zoom lens, 8 elements, 28.81 to 80.44 mm, f/3.6 to 7

- lens: US5867325A/embodiment-9
- source: US5867325A
- example: Embodiment 9, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.81 to 80.44
- f_number: 3.6 to 7
- half_field_deg: 37.62 to 14.76
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens ranging to wide angles". It has 8
elements and 2 aspheric surfaces. The focal length is 28.81 to 80.44 mm at f/3.6 to 7, with a half
field of 37.62 to 14.76 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d13 | d17 |
|---|---|---|---|---|---|---|
| 1 | 28.81 | 3.6 | 37.62 | 16.6236 | 6.909 | 13.307699 |
| 2 | 44.74 | 4.64 | 25.39 | 8.2806 | 4.5256 | 25.338205 |
| 3 | 80.44 | 7 | 14.76 | 1.2806 | 2.8711 | 49.491017 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -86.5235 | 1.4086 | 1.79668 / 45.37 | element 1 |
| 2 | 18.5293 | 3.2257 | air | asphere |
| 3 | 23.108 | 3.8417 | 1.74 / 28.24 | element 2 |
| 4 | 62.4446 | d4 | air |  |
| 5 | 18.0979 | 5.122 | 1.48749 / 70.45 | element 3 |
| 6 | -188.8233 | 1.5367 | air |  |
| 7 | infinity | 1.9208 | air |  |
| 8 | 21.6259 | 5.4332 | 1.56384 / 60.82 | element 4, asphere |
| 9 | -22.477 | 1.2806 | 1.86074 / 23.01 | element 5 |
| 10 | -67.7695 | 0.6403 | air |  |
| 11 | infinity | 3.6173 | air | stop |
| 12 | 82.0148 | 1.2806 | 1.84042 / 43.35 | element 6 |
| 13 | 24.1626 | d13 | air |  |
| 14 | 79.024 | 4.9942 | 1.6727 / 32.17 | element 7 |
| 15 | -26.7277 | 2.6359 | air |  |
| 16 | -12.848 | 1.2806 | 1.7481 / 52.3 | element 8 |
| 17 | -81.4863 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -5.4013E-06 | 2.8237E-08 | -3.8013E-10 | 7.3182E-13 |
| 8 | 0 | -3.006E-05 | 1.731E-08 | -2.787E-09 | 1.0544E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.81 | mm | 0.115 | printed | lens table of Embodiment 9 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.3078 | mm | 0.0532 | printed | lens table of Embodiment 9 in text.md |
| f_2 | focal length | position 2 | 44.74 | mm | 0.179 | printed | lens table of Embodiment 9 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 25.3383 | mm | 0.101 | printed | lens table of Embodiment 9 in text.md |
| f_3 | focal length | position 3 | 80.44 | mm | 0.322 | printed | lens table of Embodiment 9 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 49.491 | mm | 0.198 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
