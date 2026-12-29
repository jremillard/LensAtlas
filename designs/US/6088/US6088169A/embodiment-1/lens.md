# Zoom lens, 5 elements, 2.808 to 5.377 mm, f/2.81 to 5.38

- lens: US6088169A/embodiment-1
- source: US6088169A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.808 to 5.377
- f_number: 2.81 to 5.38
- half_field_deg: 35.5 to 20.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Wide-angle zoom lens". It has 5
elements and 3 aspheric surfaces. The focal length is 2.808 to 5.377 mm at f/2.81 to 5.38, with a
half field of 35.5 to 20.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: 4.9033 behind surface 2, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d4 | d6 | d11 |
|---|---|---|---|---|---|---|---|
| 1 | 2.808 | 2.81 | 35.5 | 10.0068 | 1.05 | 1.275 | 0.252859 |
| 2 | 3.926 | 3.93 | 27 | 7.4139 | 2.3205 | 2.5974 | 0.252833 |
| 3 | 5.377 | 5.38 | 20.4 | 5.4033 | 1.9779 | 4.9506 | 0.253217 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.361 | 1.1 | 1.49023 / 57.6 | element 1 |
| 2 | 2.2525 | d2 | air | asphere |
| 3 | 5.0223 | 2.25 | 1.49023 / 57.6 | element 2 |
| 4 | -36.6484 | d4 | air | asphere |
| 5 | 4.7555 | 1.65 | 1.49023 / 57.6 | element 3 |
| 6 | 8.9267 | d6 | air | asphere |
| 7 | 15.9766 | 3 | 1.7725 / 49.6 | element 4 |
| 8 | -3.0277 | 1 | 1.84666 / 23.8 | element 5 |
| 9 | -22.9313 | 2 | air |  |
| 10 | infinity | 0.55 | 1.51633 / 64.1 |  |
| 11 | infinity | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.906725 | 3.3203E-03 | 3.5547E-04 | 1.1938E-08 | 1.2E-13 |
| 4 | -6.91576 | -3.9728E-04 | 1.1265E-04 | 1.8674E-08 | 2.4461E-14 |
| 6 | -18.81706 | 7.6123E-03 | 1.516E-05 | -3.2824E-07 | -0.0000000001553 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.808 | mm | 0.0112 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.253 | mm | 0.006 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 3.926 | mm | 0.0157 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.253 | mm | 0.006 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 5.377 | mm | 0.0215 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.253 | mm | 0.006 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints one distance from surface 2 to the stop, 4.9033, and does not say for which
  position.
