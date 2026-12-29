# Zoom lens, 7 elements, 39.1 to 102 mm, f/3.9 to 10.2

- lens: US5751498A/embodiment-2
- source: US5751498A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.1 to 102
- f_number: 3.9 to 10.2
- half_field_deg: 28.4 to 11.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 7
elements and 2 aspheric surfaces. The focal length is 39.1 to 102 mm at f/3.9 to 10.2, with a half
field of 28.4 to 11.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1.1 behind surface 9, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d13 |
|---|---|---|---|---|---|
| 1 | 39.1 | 3.9 | 28.4 | 12.65 | 9.609745 |
| 2 | 70 | 7 | 17 | 5.87 | 35.195091 |
| 3 | 102 | 10.2 | 11.9 | 3.17 | 61.790449 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.512 | 2.1 | 1.48749 / 70.2 | element 1 |
| 2 | 49.26 | 1.58 | air |  |
| 3 | -15.294 | 1.35 | 1.83481 / 42.7 | element 2 |
| 4 | -30.778 | 3.66 | air |  |
| 5 | 149.034 | 2.87 | 1.51633 / 64.1 | element 3 |
| 6 | -16.836 | 0.1 | air |  |
| 7 | 98.227 | 3.42 | 1.51742 / 52.4 | element 4 |
| 8 | -11.278 | 1.55 | 1.834 / 37.2 | element 5 |
| 9 | -22.266 | d9 | air |  |
| 10 | -43.815 | 2.58 | 1.58547 / 29.9 | element 6, asphere |
| 11 | -25.397 | 4.81 | air | asphere |
| 12 | -10.675 | 1.5 | 1.72916 / 54.7 | element 7 |
| 13 | -65.116 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | 3.7425E-05 | 5.8266E-07 | -2.1222E-09 |
| 11 | 0 | -2.1131E-05 | 3.641E-07 | -4.646E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.1 | mm | 0.156 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.59 | mm | 0.0384 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 35.19 | mm | 0.141 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 102 | mm | 0.408 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 61.69 | mm | 0.247 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
