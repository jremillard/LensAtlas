# Zoom lens, 5 elements, 2.9 to 5.899 mm, f/2.9 to 5.9

- lens: US6088169A/embodiment-3
- source: US6088169A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.9 to 5.899
- f_number: 2.9 to 5.9
- half_field_deg: 34.6 to 18.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Wide-angle zoom lens". It has 5
elements and 2 aspheric surfaces. The focal length is 2.9 to 5.899 mm at f/2.9 to 5.9, with a half
field of 34.6 to 18.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: 4.0712 behind surface 2, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d4 | d6 | d11 |
|---|---|---|---|---|---|---|---|
| 1 | 2.9 | 2.9 | 34.6 | 9.4185 | 1.05 | 1.275 | 0.539133 |
| 2 | 4.466 | 4.94 | 22.1 | 6.366 | 3.5349 | 1.8426 | 0.539003 |
| 3 | 5.899 | 5.9 | 18.7 | 4.5862 | 3.2677 | 3.8896 | 0.538579 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.1519 | 1.1 | 1.58364 / 30.3 | element 1 |
| 2 | 2.6329 | d2 | air | asphere |
| 3 | 5.5044 | 2.25 | 1.49023 / 57.6 | element 2 |
| 4 | -8.403 | d4 | air | asphere |
| 5 | 20.5805 | 1.65 | 1.49023 / 57.6 | element 3 |
| 6 | -22.7535 | d6 | air |  |
| 7 | 22.7163 | 1 | 1.84667 / 23.8 | element 4 |
| 8 | 2.4592 | 3 | 1.713 / 53.9 | element 5 |
| 9 | -14.9159 | 2 | air |  |
| 10 | infinity | 0.55 | 1.51633 / 64.1 |  |
| 11 | infinity | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.824371 | 6.8044E-03 | -2.6708E-03 | 9.0732E-04 | -1.1809E-04 |
| 4 | -6.91576 | 1.2531E-03 | 1.7286E-05 | 1.584E-06 | -8.8285E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.9 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.539 | mm | 0.006 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 4.466 | mm | 0.0179 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.539 | mm | 0.006 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 5.899 | mm | 0.0236 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.539 | mm | 0.006 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints one distance from surface 2 to the stop, 4.0712, and does not say for which
  position.
