# Zoom lens, 12 elements, 10.3 to 24.3 mm, f/3.2 to 4.6

- lens: US7075730B2/embodiment-6
- source: US7075730B2
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.3 to 24.3
- f_number: 3.2 to 4.6
- half_field_deg: 52.9 to 29.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
including the same". It has 12 elements and 3 aspheric surfaces. The focal length is 10.3 to 24.3 mm
at f/3.2 to 4.6, with a half field of 52.9 to 29.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d13 | d17 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 10.3 | 3.2 | 52.9 | 25.67 | 1.25 | 11.81 | 36.577963 |
| 2 | 17.6 | not given | not given | 9.76 | 7.82 | 5.25 | 48.269043 |
| 3 | 24.3 | 4.6 | 29.3 | 3.81 | 11.19 | 1.88 | 59.951175 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10448.091 | 3.4 | 1.693501 / 53.2 | element 1, asphere |
| 2 | 18.781 | 15.15 | air |  |
| 3 | -100.501 | 1.2 | 1.772499 / 49.6 | element 2 |
| 4 | 20.147 | 0.16 | 1.52421 / 51.4 | element 3 |
| 5 | 19.787 | 1.41 | air | asphere |
| 6 | 22.166 | 5.3 | 1.805181 / 25.4 | element 4 |
| 7 | 97.935 | d7 | air |  |
| 8 | 124.556 | 0.95 | 1.834807 / 42.7 | element 5 |
| 9 | 17.063 | 2.62 | 1.51633 / 64.1 | element 6 |
| 10 | -83.672 | 1.01 | air |  |
| 11 | infinity | 0.8 | air | stop |
| 12 | 28.856 | 2.9 | 1.517417 / 52.4 | element 7 |
| 13 | -38.63 | d13 | air |  |
| 14 | -26.466 | 1.13 | 1.772499 / 49.6 | element 8 |
| 15 | 71.048 | 0.2 | air |  |
| 16 | 36.519 | 3.09 | 1.72825 / 28.5 | element 9 |
| 17 | -221.184 | d17 | air |  |
| 18 | 18.118 | 6.74 | 1.43875 / 95 | element 10 |
| 19 | -55.417 | 0.15 | air |  |
| 20 | 97.831 | 1 | 1.834807 / 42.7 | element 11 |
| 21 | 14.055 | 7.2 | 1.48749 / 96 | element 12 |
| 22 | -35.924 | d22 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 2.34783E-05 | -4.58852E-08 | 7.33713E-11 | -6.89739E-14 | 2.96011E-17 |
| 5 | 0 | 1.36829E-05 | -1.55276E-07 | 2.28744E-10 | 5.21833E-14 | 1.89902E-15 |
| 22 | 0 | 3.53195E-05 | 1.69354E-07 | -5.14294E-11 | 1.65007E-12 | 4.84168E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.3 | mm | 0.051 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 17.6 | mm | 0.0704 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 24.3 | mm | 0.0972 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
