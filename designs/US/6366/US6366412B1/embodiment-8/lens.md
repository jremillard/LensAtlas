# Reproduction lens, 6 elements, 100 mm

- lens: US6366412B1/embodiment-8
- source: US6366412B1
- example: Embodiment 8, in text.md
- type: reproduction lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: not given
- half_field_deg: 17.24
- magnification: -0.7567
- wavelength_um: 0.5461
- reading: program

## Description

A reproduction lens by Fuji Photo Optical Co., Ltd. from the patent "Lens system for reading images
and image reader". It has 6 elements with spherical surfaces only. The focal length is 100 mm, with
a half field of 17.24 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at a distance of 195.38 from surface 1.
- Stop: surface 7.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 17.239 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.29 | 5.76 | 1.7923 / 47.4 | element 1 |
| 2 | 115.52 | 0.65 | air |  |
| 3 | 41.97 | 5.16 | 1.4985 / 81.5 | element 2 |
| 4 | infinity | 0 | air |  |
| 5 | infinity | 1.45 | 1.658 / 39.7 | element 3 |
| 6 | 24.3 | 12.32 | air |  |
| 7 | infinity | 11.26 | air | stop |
| 8 | -16.53 | 1.38 | 1.658 / 39.7 | element 4 |
| 9 | -99.21 | 0 | air |  |
| 10 | -99.21 | 6.46 | 1.4985 / 81.5 | element 5 |
| 11 | -23.32 | 0.69 | air |  |
| 12 | -105.78 | 5.07 | 1.7992 / 45.2 | element 6 |
| 13 | -35.31 | 145.189 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Object distance: calculated from the printed magnification, -0.7567, like the distance of the
  image.
