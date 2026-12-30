# Zoom lens, 10 elements, 28.84 to 68.38 mm, f/4 to 4.5

- lens: US4726666A/embodiment-6
- source: US4726666A
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.84 to 68.38
- f_number: 4 to 4.5
- half_field_deg: 38 to 17.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konishiroku Photo Industry Co., Ltd. from the patent "Two-group zoom lens". It has 10
elements and 2 aspheric surfaces. The focal length is 28.84 to 68.38 mm at f/4 to 4.5, with a half
field of 38 to 17.5 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d20 |
|---|---|---|---|---|---|
| 1 | 28.84 | 4 | 38 | 35.52 | 36.174276 |
| 2 | 43.81 | not given | not given | 15 | 47.516357 |
| 3 | 68.38 | 4.5 | 17.5 | 0.8 | 66.127097 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.642 | 4.3 | 1.58913 / 61 | element 1 |
| 2 | 260.226 | 0.2 | air |  |
| 3 | 76.908 | 1.8 | 1.834 / 37.2 | element 2 |
| 4 | 22.513 | 6.6 | air |  |
| 5 | 8999.654 | 1.4 | 1.713 / 53.8 | element 3 |
| 6 | 34.871 | 4.97 | air |  |
| 7 | 36.119 | 4.3 | 1.80518 / 25.4 | element 4 |
| 8 | 133.249 | d8 | air |  |
| 9 | 27.418 | 3.4 | 1.61272 / 58.7 | element 5 |
| 10 | 117.122 | 2.3 | air |  |
| 11 | 23.889 | 3.4 | 1.60311 / 60.7 | element 6 |
| 12 | 44.828 | 0.2 | air |  |
| 13 | 21.648 | 3.4 | 1.60311 / 60.7 | element 7 |
| 14 | 35.021 | 1 | air |  |
| 15 | 161.515 | 4 | 1.84666 / 23.8 | element 8 |
| 16 | 16.01 | 2.68 | air |  |
| 17 | 24.944 | 3.9 | 1.62004 / 36.3 | element 9 |
| 18 | -59.545 | 1.9 | air |  |
| 19 | -94.452 | 1.5 | 1.8044 / 39.6 | element 10, asphere |
| 20 | 1450.654 | d20 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 19 | -59.6686 | -3.98098E-06 | -7.66004E-08 | -5.65091E-10 | -1.09887E-11 | 7.38007E-14 |
| 20 | -8.22236 | 2.38031E-05 | -5.63324E-08 | -1.24439E-09 | 7.39359E-12 | -4.08079E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.84 | mm | 0.115 | printed | lens table of Embodiment 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 36.17 | mm | 0.145 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 43.81 | mm | 0.175 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 68.38 | mm | 0.274 | printed | lens table of Embodiment 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 47.52 | mm | 0.19 | printed | lens table of Embodiment 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 66.13 | mm | 0.265 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- A10 of surface 20: the patent prints -7.39359 x 10^-12. The sign is wrong: with plus the rays on
  the axis meet within 0.006 mm at every position, with minus within 0.15 mm at 68 mm, and only plus
  gives the printed displacement of the aspheric surfaces, -6.33 x 10^-4 fII.
