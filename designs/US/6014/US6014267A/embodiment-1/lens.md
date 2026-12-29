# Zoom lens, 11 elements, 50 to 34 mm, f/3

- lens: US6014267A/embodiment-1
- source: US6014267A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 50 to 34
- f_number: 3
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Variable magnification optical system". It has 11
elements and 2 aspheric surfaces. The focal length is 50 to 34 mm at f/3. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d23 |
|---|---|---|---|---|---|---|
| 1 | 50 | 3 | not given | 2 | 19.217 | -0.000085 |
| 2 | 42 | 3 | not given | 16.249 | 10.859 | -0.000446 |
| 3 | 34 | 3 | not given | 37.203 | 2.5 | 0.000055 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 318.607 | 3.3 | 1.497 / 81.61 | element 1 |
| 2 | 23.806 | 7.3 | air |  |
| 3 | 46.016 | 4.8 | 1.493 / 58.34 | element 2, asphere |
| 4 | 52.509 | 23.6 | air |  |
| 5 | -25.607 | 7.3 | 1.62041 / 60.29 | element 3 |
| 6 | -27.257 | d6 | air |  |
| 7 | -364.469 | 3 | 1.80518 / 25.43 | element 4 |
| 8 | 79.25 | 8.8 | 1.67 / 57.07 | element 5 |
| 9 | -79.25 | 0.25 | air |  |
| 10 | 65.499 | 6.2 | 1.67 / 57.07 | element 6 |
| 11 | -818.003 | d11 | air |  |
| 12 | infinity | 1.8 | air | stop |
| 13 | -157.604 | 2.7 | 1.7545 / 51.57 | element 7 |
| 14 | 61.878 | 5.5 | 1.80518 / 25.43 | element 8 |
| 15 | 574.386 | 50 | air |  |
| 16 | 333.262 | 3 | 1.84666 / 23.82 | element 9 |
| 17 | 50.75 | 4.5 | air |  |
| 18 | 103.719 | 7.5 | 1.493 / 58.34 | element 10 |
| 19 | -155.682 | 0.3 | air | asphere |
| 20 | 66.646 | 12 | 1.497 / 81.61 | element 11 |
| 21 | -55.102 | 27.929 | air |  |
| 22 | infinity | 35.5 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 1 | 3.0729E-06 | 1.531E-09 | 2.6608E-12 | 7.0583E-15 |
| 19 | 0 | 1.5894E-06 | 4.8852E-10 | -3.9042E-13 | 8.425E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 50 | mm | 0.2 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 42 | mm | 0.168 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 34 | mm | 0.136 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
