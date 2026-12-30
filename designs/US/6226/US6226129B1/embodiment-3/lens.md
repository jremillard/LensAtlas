# Projection lens, 10 elements, 70 mm

- lens: US6226129B1/embodiment-3
- source: US6226129B1
- example: Embodiment 3, in text.md
- type: projection lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -0.166667
- focal_length_mm: 70
- numerical_aperture: 0.169
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Fuji Xerox Co., Ltd. from the patent "Imaging optical system and image forming
apparatus". It has 10 elements with spherical surfaces only. The focal length is 70 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 327.4601 from surface 1.
- Stop: surface 13.
- Aperture: numerical aperture 0.169.
- Fields, object height in mm, in y: 150.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.628 | 18.251 | 1.834 / 37.3451 | element 1 |
| 2 | 1252.6 | 8.737 | air |  |
| 3 | -455.89 | 2.4 | 1.846663 / 23.7848 | element 2 |
| 4 | 391.48 | 0.1 | air |  |
| 5 | 36.352 | 2.858 | 1.804199 / 46.5025 | element 3 |
| 6 | 21.368 | 13.785 | air |  |
| 7 | 1597.3 | 12.577 | 1.589128 / 61.2526 | element 4 |
| 8 | 35.524 | 20.969 | air |  |
| 9 | 443.61 | 7.351 | 1.696802 / 55.4597 | element 5 |
| 10 | -34.199 | 0.1 | air |  |
| 11 | -44.538 | 2.4 | 1.672701 / 32.1733 | element 6 |
| 12 | -201.57 | 0.1 | air |  |
| 13 | infinity | 26.994 | air | stop |
| 14 | -100.09 | 2.4 | 1.846663 / 23.7848 | element 7 |
| 15 | 123.95 | 12.698 | 1.589128 / 61.2526 | element 8 |
| 16 | -56.086 | 0.1 | air |  |
| 17 | 223.12 | 8.179 | 1.804199 / 46.5025 | element 9 |
| 18 | -138.739 | 85.758 | air |  |
| 19 | 88.897 | 20 | 1.804199 / 46.5025 | element 10 |
| 20 | 205.17 | 30.507041 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 70 | mm | 0.28 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance: calculated from the printed magnification 6, -0.166667. The patent does not print
  the distance.
- The lens images an array of lasers onto a drum, six times larger. The table begins at the drum, so
  the light runs from the last surface to the first. Here the drum is the object: its height is the
  printed image height of 150 mm, and the magnification is -1/6. The numerical aperture is the one
  at the lasers.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
