# Zoom lens, 9 elements, 8.2 to 23.2 mm, f/2.8 to 5.1

- lens: US6333823B1/embodiment-10
- source: US6333823B1
- example: Embodiment 10, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.2 to 23.2
- f_number: 2.8 to 5.1
- half_field_deg: 30.7 to 11.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 9
elements and one aspheric surface. The focal length is 8.2 to 23.2 mm at f/2.8 to 5.1, with a half
field of 30.7 to 11.3 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d8 | d11 | d18 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 8.2 | 2.8 | 30.7 | 2.145 | 10.63 | 10.622 | 5.415 | -0.003335 |
| 2 | 21.25 | 4.6 | 12.3 | 11.429 | 1.346 | 2.553 | 13.484 | -0.006383 |
| 3 | 23.2 | 5.1 | 11.3 | 11.249 | 1.526 | 0.943 | 15.094 | -0.007123 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.767 | 4.702 | 1.48749 / 70.2 | element 1 |
| 2 | 291.119 | d2 | air |  |
| 3 | 45.594 | 1.4 | 1.834 / 37.2 | element 2 |
| 4 | 7.88 | 3.737 | air |  |
| 5 | -40.221 | 1.3 | 1.804 / 46.6 | element 3 |
| 6 | 21.809 | 0.701 | air |  |
| 7 | 15.136 | 3.2 | 1.80518 / 25.4 | element 4 |
| 8 | -159.484 | d8 | air |  |
| 9 | infinity | 10 | 1.51633 / 64.1 |  |
| 10 | infinity | 1 | air |  |
| 11 | infinity | d11 | air | stop in the patent, stop |
| 12 | 9.145 | 2.779 | 1.497 / 81.6 | 11 in the patent, element 5 |
| 13 | -73.091 | 0.1 | air | 12 in the patent |
| 14 | 8.614 | 2.611 | 1.48749 / 70.2 | 13 in the patent, element 6 |
| 15 | 930.807 | 1.2 | 1.84666 / 23.8 | 14 in the patent, element 7 |
| 16 | 17.387 | 1.369 | air | 15 in the patent |
| 17 | 20.141 | 1.3 | 1.6691 / 55.4 | 16 in the patent, element 8, asphere |
| 18 | 7.982 | d18 | air | 17 in the patent |
| 19 | -42.809 | 2 | 1.7847 / 26.3 | 18 in the patent, element 9 |
| 20 | -17.73 | 5 | air | 19 in the patent |
| 21 | infinity | 3.79 | 1.51633 / 64.1 | 20 in the patent |
| 22 | infinity | d22 | air | 21 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 17 | 0 | -7.078E-04 | -9.649E-06 | -6.666E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.2 | mm | 0.051 | printed | lens table of Embodiment 10 in text.md |
| f_2 | focal length | position 2 | 21.25 | mm | 0.085 | printed | lens table of Embodiment 10 in text.md |
| f_3 | focal length | position 3 | 23.2 | mm | 0.0928 | printed | lens table of Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
