# Camera lens, 7 elements, 6.15 mm

- lens: US6124984A/embodiment-1
- source: US6124984A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.15
- f_number: not given
- half_field_deg: 26.86
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Variable magnification optical zoom lens
system". It has 7 elements with spherical surfaces only. The focal length is 6.15 mm, with a half
field of 26.86 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 8.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 26.86 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 473.7284 | 0.8 | 1.713 / 53.93 | element 1 |
| 2 | 7.5834 | 1.5 | 1.84666 / 23.83 | element 2 |
| 3 | 10.7996 | 11.9077 | air |  |
| 4 | 4.4943 | 1.05 | 1.6516 / 58.44 | element 3 |
| 5 | 17.4628 | 0.1 | air |  |
| 6 | 5.2089 | 1.05 | 1.62041 / 60.35 | element 4 |
| 7 | 758.6627 | 0.3 | air |  |
| 8 | infinity | 1 | air | stop |
| 9 | -5.1845 | 0.8 | 1.79504 / 28.56 | element 5 |
| 10 | 3.8581 | 1.146 | air |  |
| 11 | 20.6146 | 1.4 | 1.744 / 45 | element 6 |
| 12 | -8.1272 | 1.8955 | air |  |
| 13 | 15.6141 | 1.5 | 1.7725 / 49.61 | element 7 |
| 14 | -14.226 | 0.5 | air |  |
| 15 | infinity | 3.05 | 1.5168 / 64.2 |  |
| 16 | infinity | 0.999684 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.15 | mm | 0.0246 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 3, 12 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
