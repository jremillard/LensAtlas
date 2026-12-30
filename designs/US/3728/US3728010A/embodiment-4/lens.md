# Zoom lens, 10 elements, 248 to 258 mm, f/11

- lens: US3728010A/embodiment-4
- source: US3728010A
- example: Embodiment 4 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 248 to 258
- f_number: 11
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Co., Ltd. from the patent "Variable-magnifying-power symmetrical lens system".
It has 10 elements with spherical surfaces only. The focal length is 248 to 258 mm at f/11. The
table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 3.31 behind surface 9, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d2 | d16 | d18 |
|---|---|---|---|---|---|
| 1 | 248 | 11 | 1.72 | 1.72 | 215.0148 |
| 2 | 258 | 11 | 20.585 | 20.585 | 201.5864 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.1 | 4.63 | 1.54625 / 59.7 | element 1 |
| 2 | 75.254 | d2 | air |  |
| 3 | 85.9 | 3.45 | 1.53933 / 48.9 | element 2 |
| 4 | 69.173 | 2.41 | air |  |
| 5 | 53.785 | 8.94 | 1.68641 / 55.5 | element 3 |
| 6 | -144.61 | 2.63 | 1.63306 / 47 | element 4 |
| 7 | 42.326 | 2.9 | air |  |
| 8 | 59.235 | 5.29 | 1.61725 / 46.2 | element 5 |
| 9 | 88.855 | 6.62 | air |  |
| 10 | -88.855 | 5.29 | 1.61725 / 46.2 | element 6 |
| 11 | -59.235 | 2.9 | air |  |
| 12 | -42.326 | 2.63 | 1.63306 / 47 | element 7 |
| 13 | 144.61 | 8.94 | 1.68641 / 55.5 | element 8 |
| 14 | -53.785 | 2.41 | air |  |
| 15 | -69.173 | 3.45 | 1.53933 / 48.9 | element 9 |
| 16 | -85.9 | d16 | air |  |
| 17 | -75.254 | 4.63 | 1.54625 / 59.7 | element 10 |
| 18 | -67.1 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 248 | mm | 2.4 | printed | Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 258 | mm | 4.7 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens is symmetric about its center, and the table is damaged: radii 1, 2, 17 and 18 come from
  the claims (their signs from the symmetry), the last glass thickness is printed as 4.36 and taken
  as 4.63, and radius 11 is printed as -59.259 and taken as -59.235.
- The table gives focal lengths of 245.9 and 253.9 mm. The patent prints "248 mm - 258 mm", the same
  round range as for its first embodiment.
- The lens is used at magnifications from 0.7 to 1.4; the two spaces beside the outer elements grow
  and shrink together.
- The table was read by an AI from the text of the patent and traced before it was taken.
