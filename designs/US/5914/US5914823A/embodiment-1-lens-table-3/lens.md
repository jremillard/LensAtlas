# Camera lens, 7 elements, 25.76 mm, f/2.5

- lens: US5914823A/embodiment-1-lens-table-3
- source: US5914823A
- example: Embodiment 1 lens table 3, in text.md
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
- Stop: 24.999 behind surface 2, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.24 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.9171 | 9.9358 | 1.47454 | element 1 |
| 2 | 11.4855 | 26.4008 | air |  |
| 3 | 320.9305 | 3.567 | 1.44491 | element 2 |
| 4 | -19.9207 | 0.1001 | air |  |
| 5 | 13.9293 | 6.6087 | 1.44491 | element 3 |
| 6 | -13.21 | 0 | air |  |
| 7 | -13.21 | 1.0131 | 1.47454 | element 4 |
| 8 | 9.6419 | 1.0061 | air |  |
| 9 | 9.8346 | 6.3403 | 1.44491 | element 5 |
| 10 | -14.415 | 1.0033 | air |  |
| 11 | -11.8551 | 1.0006 | 1.47454 | element 6 |
| 12 | 9.5828 | 1.0031 | air |  |
| 13 | 11.6447 | 3.8428 | 1.44491 | element 7 |
| 14 | -7240.6751 | 2 | air |  |
| 15 | infinity | 2.55 | 1.47454 |  |
| 16 | infinity | 11.589918 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25.76 | mm | 0.103 | printed | lens table of Embodiment 1 lens table 3 in text.md |
| f_g1 | focal length, first group, surfaces 1 to 4 |  | 66.051 | mm | 0.528 | printed | lens table of Embodiment 1 lens table 3 in text.md |
| f_g2 | focal length, second group, surfaces 5 to 10 |  | 20.125 | mm | 0.161 | printed | lens table of Embodiment 1 lens table 3 in text.md |
| f_g3 | focal length, third group, surfaces 11 to 14 |  | -20.608 | mm | 0.165 | printed | lens table of Embodiment 1 lens table 3 in text.md |
| f_e3 | focal length, element 3, surfaces 5 to 6 |  | 16.496 | mm | 0.132 | printed | lens table of Embodiment 1 lens table 3 in text.md |
| f_e4 | focal length, element 4, surfaces 7 to 8 |  | -11.5 | mm | 0.092 | printed | lens table of Embodiment 1 lens table 3 in text.md |
| f_e5 | focal length, element 5, surfaces 9 to 10 |  | 14.273 | mm | 0.114 | printed | lens table of Embodiment 1 lens table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the text puts it 1.4018 mm in front of surface 3.
- The table does not name the wavelength of its indexes. They are those of calcium fluoride and
  fused silica at the i line (365 nm), where the patent also shows the spherical aberration and
  distortion.
