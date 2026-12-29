# Zoom lens, 7 elements, 39.1 to 102 mm, f/3.9 to 10.2

- lens: US5751498A/embodiment-3
- source: US5751498A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.1 to 102
- f_number: 3.9 to 10.2
- half_field_deg: 28.4 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 7
elements and one aspheric surface. The focal length is 39.1 to 102 mm at f/3.9 to 10.2, with a half
field of 28.4 to 12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.8 behind surface 9, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d13 |
|---|---|---|---|---|---|
| 1 | 39.1 | 3.9 | 28.4 | 12.55 | 9.477857 |
| 2 | 70 | 7 | 17 | 5.42 | 35.81486 |
| 3 | 102 | 10.2 | 12 | 2.59 | 63.074016 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.55 | 2.1 | 1.48749 / 70.2 | element 1 |
| 2 | 42.672 | 1.65 | air |  |
| 3 | -15.428 | 1.66 | 1.834 / 37.2 | element 2 |
| 4 | -30.458 | 3.06 | air |  |
| 5 | 631.122 | 2.8 | 1.51633 / 64.1 | element 3 |
| 6 | -16.98 | 0.1 | air |  |
| 7 | 91.952 | 3.42 | 1.53996 / 59.5 | element 4 |
| 8 | -11.244 | 1.6 | 1.804 / 46.6 | element 5 |
| 9 | -23.784 | d9 | air |  |
| 10 | -42.469 | 2.48 | 1.58547 / 29.9 | element 6, asphere |
| 11 | -26.49 | 5.04 | air |  |
| 12 | -10.416 | 1.5 | 1.71299 / 53.9 | element 7 |
| 13 | -48.829 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | 5.9622E-05 | 2.5265E-07 | 2.8963E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.1 | mm | 0.156 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.47 | mm | 0.0379 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 35.81 | mm | 0.143 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 102 | mm | 0.408 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 63.08 | mm | 0.252 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
