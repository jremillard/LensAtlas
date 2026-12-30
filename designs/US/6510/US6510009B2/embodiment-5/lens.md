# Zoom lens, 7 elements, 29 to 89.1 mm, f/5.8 to 11.5

- lens: US6510009B2/embodiment-5
- source: US6510009B2
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 89.1
- f_number: 5.8 to 11.5
- half_field_deg: 38.1 to 13.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Wide-angle zoom lens and photographing
apparatus using the same". It has 7 elements and one aspheric surface. The focal length is 29 to 89.1
mm at f/5.8 to 11.5, with a half field of 38.1 to 13.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d15 |
|---|---|---|---|---|---|
| 1 | 29 | 5.8 | 38.1 | 12.7755 | 6.892019 |
| 2 | 50.2 | 8.4 | 23.8 | 5.54481 | 29.27039 |
| 3 | 89.1 | 11.5 | 13.8 | 1.23674 | 70.277606 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -24.421 | 2.98 | 1.8044 / 39.59 | element 1 |
| 2 | 51.1635 | 0.4496 | air |  |
| 3 | 29.2635 | 2.3 | 1.52542 / 55.78 | element 2, asphere |
| 4 | 35.0592 | 0.6098 | air |  |
| 5 | 355.3994 | 2.7887 | 1.51633 / 64.14 | element 3 |
| 6 | -22.3932 | 1.3343 | air |  |
| 7 | 49.3034 | 5.1349 | 1.51633 / 64.14 | element 4 |
| 8 | -13.1547 | 1 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -259.5757 | 4.0024 | 1.48749 / 70.23 | element 5 |
| 11 | -15.4972 | 0.3 | air |  |
| 12 | -22.3595 | 1.1 | 1.6968 / 55.53 | element 6 |
| 13 | -124.0111 | 3.9989 | air |  |
| 14 | -12.153 | 1.8 | 1.6968 / 55.53 | element 7 |
| 15 | -88.8217 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -1.7665E-04 | -1.3885E-06 | -6.1087E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 6.8919 | mm | 0.0276 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 50.2 | mm | 0.201 | printed | lens table of Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 29.26964 | mm | 0.117 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 89.1 | mm | 0.356 | printed | lens table of Embodiment 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 70.27398 | mm | 0.281 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
