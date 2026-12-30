# Camera lens, 7 elements, 25.76 mm, f/2.5

- lens: US5914823A/table-i
- source: US5914823A
- example: Table I, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 25.76
- f_number: 2.5
- half_field_deg: 17.24
- wavelength_um: 0.365
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Camera lens systems". It has 7
elements with spherical surfaces only. The focal length is 25.76 mm at f/2.5, with a half field of
17.24 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.365 um (i line).

## System

- Object at infinity.
- Stop: 25 behind surface 2, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.24 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.966 | 9.9262 | 1.47454 | element 1 |
| 2 | 11.28 | 25.9857 | air |  |
| 3 | 52.4481 | 3.7473 | 1.44491 | element 2 |
| 4 | -22.0621 | 0.1 | air |  |
| 5 | 15.9527 | 5.4006 | 1.44491 | element 3 |
| 6 | -16.6354 | 0.7501 | air |  |
| 7 | -13.0937 | 1 | 1.47454 | element 4 |
| 8 | 9.5032 | 1.0001 | air |  |
| 9 | 11.3864 | 6.7394 | 1.44491 | element 5 |
| 10 | -11.1132 | 0.9999 | air |  |
| 11 | -13.9526 | 1 | 1.47454 | element 6 |
| 12 | 9.6928 | 1 | air |  |
| 13 | 11.2385 | 4.8019 | 1.44491 | element 7 |
| 14 | infinity | 2 | air |  |
| 15 | infinity | 2.55 | 1.47454 |  |
| 16 | infinity | 11.147991 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25.76 | mm | 0.103 | printed | lens table of Table I in text.md |
| f_g1 | focal length, first group, surfaces 1 to 4 |  | 57.244 | mm | 0.458 | printed | lens table of Table I in text.md |
| f_g2 | focal length, second group, surfaces 5 to 10 |  | 22.4 | mm | 0.179 | printed | lens table of Table I in text.md |
| f_g3 | focal length, third group, surfaces 11 to 14 |  | -24.769 | mm | 0.198 | printed | lens table of Table I in text.md |
| f_e3 | focal length, element 3, surfaces 5 to 6 |  | 19.31 | mm | 0.154 | printed | lens table of Table I in text.md |
| f_e4 | focal length, element 4, surfaces 7 to 8 |  | -11.429 | mm | 0.0914 | printed | lens table of Table I in text.md |
| f_e5 | focal length, element 5, surfaces 9 to 10 |  | 13.913 | mm | 0.111 | printed | lens table of Table I in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the text puts it 0.9857 mm in front of surface 3.
- The table does not name the wavelength of its indexes. They are those of calcium fluoride and
  fused silica at the i line (365 nm), where the patent also shows the spherical aberration and
  distortion.
