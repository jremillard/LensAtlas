# Camera lens, 6 elements, 1 mm

- lens: US4131335A/embodiment-7
- source: US4131335A
- example: Embodiment 7, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5461
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Photographic lens system". It has 6
elements with spherical surfaces only. The focal length is 1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), see the notes. The Abbe number is that of the d
  line.

## System

- Object at infinity.
- Stop: 0.1213 behind surface 6, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.0296 | 0.0764 | 1.81077 / 40.95 | element 1 |
| 2 | -26.4109 | 0.0023 | air |  |
| 3 | 0.4071 | 0.0456 | 1.81077 / 40.95 | element 2 |
| 4 | 0.7213 | 0.0269 | air |  |
| 5 | 2.3068 | 0.0227 | 1.70443 / 30.12 | element 3 |
| 6 | 0.3311 | 0.2426 | air |  |
| 7 | -0.2981 | 0.0227 | 1.74618 / 28.29 | element 4 |
| 8 | -1.0049 | 0.0838 | 1.79013 / 44.18 | element 5 |
| 9 | -0.3617 | 0.0023 | air |  |
| 10 | 17.5662 | 0.0523 | 1.71615 / 53.89 | element 6 |
| 11 | -0.7886 | 0.858973 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 7 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.8591 | mm | 0.006 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 10 is printed as -17.5662 and taken as 17.5662. As
  printed, the focal length does not follow from the table. A program tried every single wrong
  digit, lost sign and shifted decimal point. This is the change that gives the printed focal length
  and the sharpest picture.
- Index: the patent says that its embodiments 6 to 13 are designed for the e line and that their
  numbers are for that line. 1.81077 / 40.95 is the glass with 1.80610 at the d line.
