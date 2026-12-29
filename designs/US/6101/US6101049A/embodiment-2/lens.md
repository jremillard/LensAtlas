# Reproduction lens, 6 elements, 100 mm

- lens: US6101049A/embodiment-2
- source: US6101049A
- example: Embodiment 2, in text.md
- type: reproduction lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: not given
- half_field_deg: 17.1
- magnification: -0.189
- wavelength_um: 0.5461
- reading: program

## Description

A reproduction lens by Fuji Photo Optical Co., Ltd. from the patent "Lens used for picture image
reading and picture image reader that uses it". It has 6 elements with spherical surfaces only. The
focal length is 100 mm, with a half field of 17.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at a distance of 605.885 from surface 1.
- Stop: surface 7.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 17.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.24 | 3.95 | 1.7162 / 53.9 | element 1 |
| 2 | 66.69 | 0.38 | air |  |
| 3 | 21.79 | 2.47 | 1.6413 / 55.5 | element 2 |
| 4 | 25.38 | 0.33 | air |  |
| 5 | 27.98 | 3.17 | 1.7462 / 28.2 | element 3 |
| 6 | 16.55 | 8.09 | air |  |
| 7 | infinity | 12.14 | air | stop |
| 8 | -23.85 | 1.71 | 1.551 / 45.9 | element 4 |
| 9 | 175.65 | 0.01 | air |  |
| 10 | 175.65 | 5.44 | 1.5187 / 64.2 | element 5 |
| 11 | -48.49 | 0.27 | air |  |
| 12 | -128.11 | 4.43 | 1.7162 / 53.9 | element 6 |
| 13 | -33.44 | 91.1682 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Object distance: calculated from the printed magnification, -0.189, like the distance of the
  image.
