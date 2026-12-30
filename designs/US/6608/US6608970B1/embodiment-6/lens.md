# Zoom lens, 7 elements, 39.33 to 120.62 mm, f/5.6 to 12.8

- lens: US6608970B1/embodiment-6
- source: US6608970B1
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.33 to 120.62
- f_number: 5.6 to 12.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom optical system and camera using the
same". It has 7 elements and one aspheric surface. The focal length is 39.33 to 120.62 mm at f/5.6
to 12.8. The table gives 3 positions.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d13 |
|---|---|---|---|---|---|
| 1 | 39.33 | 5.6 | not given | 11.98 | 7.685425 |
| 2 | 68.8 | 8 | not given | 5.55 | 30.610758 |
| 3 | 120.62 | 12.8 | not given | 1.86 | 70.991849 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.2412 | 2.2 | 1.6223 / 53.17 | element 1 |
| 2 | 103.1206 | 1.531 | air |  |
| 3 | -17.9651 | 1.404 | 1.834 / 37.16 | element 2 |
| 4 | 22.61 | 5.5674 | 1.48749 / 70.23 | element 3 |
| 5 | -17.725 | 1.181 | air |  |
| 6 | 32.3186 | 1 | 1.834 / 37.16 | element 4 |
| 7 | 14.2711 | 3.5854 | 1.60342 / 38.03 | element 5 |
| 8 | -21.4113 | 1 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 635.4266 | 1.8213 | 1.52542 / 55.78 | element 6 |
| 11 | 322.6434 | 8.3558 | air | asphere |
| 12 | -10.5039 | 1.5 | 1.7725 / 49.6 | element 7 |
| 13 | -29.3897 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | -5.5507E-05 | -4.7376E-07 | 4.5431E-10 | -2.0517E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.33 | mm | 0.157 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 68.8 | mm | 0.275 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 120.62 | mm | 0.482 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
