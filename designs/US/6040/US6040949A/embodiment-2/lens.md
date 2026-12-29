# Zoom lens, 4 elements, 2.9 to 7.1 mm, f/2.9 to 7.1

- lens: US6040949A/embodiment-2
- source: US6040949A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.9 to 7.1
- f_number: 2.9 to 7.1
- half_field_deg: 34.6 to 15.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Simple wide-angle zoom lens". It has 4
elements and 3 aspheric surfaces. The focal length is 2.9 to 7.1 mm at f/2.9 to 7.1, with a half
field of 34.6 to 15.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: 8.4848 behind surface 2, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d4 | d9 |
|---|---|---|---|---|---|---|
| 1 | 2.9 | 2.9 | 34.6 | 18.6987 | 1.9525 | 3.064708 |
| 2 | 5.727 | 5.73 | 19.3 | 11.0862 | 11.0796 | 1.549087 |
| 3 | 7.1 | 7.1 | 15.7 | 9.2211 | 11.4282 | 3.065669 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.6485 | 1.2 | 1.49023 / 57.6 | element 1, asphere |
| 2 | 2.5308 | d2 | air | asphere |
| 3 | 10.7056 | 2.7187 | 1.49023 / 57.6 | element 2, asphere |
| 4 | -8.6626 | d4 | air |  |
| 5 | 6.4854 | 3.4 | 1.62299 / 58.1 | element 3 |
| 6 | -6.1834 | 0.95 | 1.84667 / 23.8 | element 4 |
| 7 | 12.7245 | 2 | air |  |
| 8 | infinity | 0.55 | 1.51633 / 64.1 |  |
| 9 | infinity | d9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.699242 | -6.2188E-03 | 6.0058E-04 | -1.9298E-05 | 2.502E-07 |
| 2 | -0.340487 | -9.3008E-03 | 0 | 3.2687E-05 | 8.4709E-06 |
| 3 | -5.939529 | -1.0246E-04 | 5.4772E-05 | -4.0461E-06 | 9.4945E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.9 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 3.0647 | mm | 0.0123 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 5.727 | mm | 0.0229 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.5491 | mm | 0.0062 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 7.1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 3.0656 | mm | 0.0123 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints one distance from surface 2 to the stop, 8.4848, and does not say for which
  position.
