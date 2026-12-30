# Reproduction lens, 6 elements, 100 mm

- lens: US6366412B1/embodiment-7
- source: US6366412B1
- example: Embodiment 7, in text.md
- type: reproduction lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: not given
- half_field_deg: 17.23
- magnification: -0.7567
- wavelength_um: 0.5461
- reading: program

## Description

A reproduction lens by Fuji Photo Optical Co., Ltd. from the patent "Lens system for reading images
and image reader". It has 6 elements with spherical surfaces only. The focal length is 100 mm, with
a half field of 17.23 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at a distance of 195.066 from surface 1.
- Stop: surface 7.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 17.233 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.56 | 5.99 | 1.7598 / 47.6 | element 1 |
| 2 | 119.92 | 0.75 | air |  |
| 3 | 40.83 | 4.88 | 1.4985 / 81.5 | element 2 |
| 4 | infinity | 0 | air |  |
| 5 | infinity | 1.49 | 1.658 / 39.7 | element 3 |
| 6 | 24.14 | 12.17 | air |  |
| 7 | infinity | 10.94 | air | stop |
| 8 | -16.37 | 1.46 | 1.658 / 39.7 | element 4 |
| 9 | -119.24 | 0 | air |  |
| 10 | -119.24 | 6.59 | 1.4985 / 81.5 | element 5 |
| 11 | -23.56 | 0.69 | air |  |
| 12 | -106.39 | 5.18 | 1.7992 / 45.2 | element 6 |
| 13 | -34.85 | 145.404 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Object distance: calculated from the printed magnification, -0.7567, like the distance of the
  image.
