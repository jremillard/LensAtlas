# Zoom lens, 14 elements, 15.5 to 46 mm, f/2.54 to 2.8

- lens: US9904044B2/embodiment-7
- source: US9904044B2
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.5 to 46
- f_number: 2.54 to 2.8
- half_field_deg: 43.68 to 17.84
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 14 elements and 3 aspheric surfaces. The focal length is 15.5 to 46 mm
at f/2.54 to 2.8, with a half field of 43.68 to 17.84 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d9 | d11 | d17 | d19 | d22 | d25 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 15.5 | 2.54 | 43.68 | 36.83 | 1.44 | 2.4 | 8.65 | 7.16 | 0.77 | 42.567696 |
| 2 | 27 | 2.65 | 28.73 | 11.75 | 10.29 | 18.62 | 6.79 | 3.71 | 6.08 | 42.578375 |
| 3 | 46 | 2.8 | 17.84 | 2.35 | 1.46 | 36.85 | 2.17 | 1.78 | 12.63 | 42.578405 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 139.603 | 2.7 | 1.496999 / 81.54 | element 1, asphere |
| 2 | 22.128 | 23.73 | air |  |
| 3 | -69.393 | 1.5 | 1.729157 / 54.68 | element 2 |
| 4 | 84.529 | 3.44 | air |  |
| 5 | 80.615 | 5.91 | 1.651597 / 58.55 | element 3 |
| 6 | -3630.207 | d6 | air |  |
| 7 | 163.62 | 7.5 | 1.6393 / 44.87 | element 4 |
| 8 | -31.897 | 1.35 | 1.805181 / 25.42 | element 5 |
| 9 | -68.026 | d9 | air |  |
| 10 | 48.822 | 8.18 | 1.43875 / 94.93 | element 6, asphere |
| 11 | -52.537 | d11 | air |  |
| 12 | infinity | 2.25 | air | stop |
| 13 | -89.826 | 0.8 | 1.834807 / 42.73 | element 7 |
| 14 | 19.759 | 3.51 | 1.84666 / 23.78 | element 8 |
| 15 | 270.773 | 3.92 | air |  |
| 16 | -24.598 | 1.2 | 1.517417 / 52.43 | element 9 |
| 17 | 112.189 | d17 | air |  |
| 18 | 200.164 | 5.93 | 1.43875 / 94.93 | element 10, asphere |
| 19 | -27.985 | d19 | air |  |
| 20 | -669.709 | 5.82 | 1.59522 / 67.74 | element 11 |
| 21 | -25.307 | 0.9 | 2.0033 / 28.27 | element 12 |
| 22 | -39.511 | d22 | air |  |
| 23 | 65.278 | 6.98 | 1.59522 / 67.74 | element 13 |
| 24 | -31.268 | 0.9 | 1.95375 / 32.32 | element 14 |
| 25 | -80.489 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 2.99107 | 6.19159E-06 | -3.22667E-09 | 5.52229E-12 | -4.81977E-15 | 2.37317E-18 |
| 10 | 0 | -3.88179E-06 | 6.19439E-09 | -4.66883E-11 | 1.38796E-13 | -1.53199E-16 |
| 18 | 0 | 2.8048E-06 | -3.1792E-08 | 6.38976E-10 | -5.01093E-12 | 1.4163E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.5 | mm | 0.062 | printed | lens table of Embodiment 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 42.55 | mm | 0.17 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 27 | mm | 0.108 | printed | lens table of Embodiment 7 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 42.55 | mm | 0.17 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 46 | mm | 0.184 | printed | lens table of Embodiment 7 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 42.55 | mm | 0.17 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
