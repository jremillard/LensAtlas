# Camera lens, 6 elements, 68.1 mm, f/4

- lens: US5930056A/embodiment-3
- source: US5930056A
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 68.1
- f_number: 4
- half_field_deg: 17.6
- magnification: -0.1653
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ricoh Company, Ltd from the patent "Gauss lens". It has 6 elements with spherical
surfaces only. The focal length is 68.1 mm at f/4, with a half field of 17.6 degrees. It is used at
a magnification of -0.1653.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 447.003 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.961 | 5.21 | 1.713 / 53.84 | element 1 |
| 2 | 74.315 | 1.18 | air |  |
| 3 | 21.882 | 4.94 | 1.51633 / 64.15 | element 2 |
| 4 | 98.91 | 2 | 1.62004 / 36.26 | element 3 |
| 5 | 14.84 | 6.79 | air |  |
| 6 | infinity | 10.77 | air | stop |
| 7 | -13.633 | 2 | 1.6727 / 32.1 | element 4 |
| 8 | -32.54 | 4.12 | 1.713 / 53.84 | element 5 |
| 9 | -19.874 | 0.24 | air |  |
| 10 | -137.015 | 5.2 | 1.6968 / 55.53 | element 6 |
| 11 | -30.397 | 53.6481 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 68.1 | mm | 0.272 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object distance: calculated from the printed magnification, -0.1653, like the distance of the
  image.
