# Camera lens, 7 elements, 25.75 mm, f/2.5

- lens: US5914823A/embodiment-1-lens-table-4
- source: US5914823A
- example: Embodiment 1 lens table 4, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 25.75
- f_number: 2.5
- half_field_deg: 17.25
- wavelength_um: 0.365
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Camera lens systems". It has 7
elements with spherical surfaces only. The focal length is 25.75 mm at f/2.5, with a half field of
17.25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.365 um (i line).

## System

- Object at infinity.
- Stop: 22.0865 behind surface 2, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.25 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.4734 | 10.0088 | 1.47454 | element 1 |
| 2 | 11.0857 | 23.4071 | air |  |
| 3 | 132.1196 | 3.4406 | 1.44491 | element 2 |
| 4 | -20.0776 | 0.1 | air |  |
| 5 | 14.6176 | 6.1359 | 1.44491 | element 3 |
| 6 | -11.7794 | 0 | air |  |
| 7 | -11.7794 | 0.9498 | 1.47454 | element 4 |
| 8 | 8.4994 | 0 | air |  |
| 9 | 8.4994 | 6.9201 | 1.44491 | element 5 |
| 10 | -14.7415 | 1.355 | air |  |
| 11 | -12.2623 | 4.8411 | 1.47454 | element 6 |
| 12 | 9.4213 | 1.2466 | air |  |
| 13 | 11.3787 | 4.2154 | 1.44491 | element 7 |
| 14 | 15532.512 | 2 | air |  |
| 15 | infinity | 2.55 | 1.47454 |  |
| 16 | infinity | 5.795028 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25.75 | mm | 0.103 | printed | lens table of Embodiment 1 lens table 4 in text.md |
| f_g1 | focal length, first group, surfaces 1 to 4 |  | 61.31 | mm | 0.49 | printed | lens table of Embodiment 1 lens table 4 in text.md |
| f_g2 | focal length, second group, surfaces 5 to 10 |  | 21.107 | mm | 0.169 | printed | lens table of Embodiment 1 lens table 4 in text.md |
| f_g3 | focal length, third group, surfaces 11 to 14 |  | -21.458 | mm | 0.172 | printed | lens table of Embodiment 1 lens table 4 in text.md |
| f_e3 | focal length, element 3, surfaces 5 to 6 |  | 15.917 | mm | 0.127 | printed | lens table of Embodiment 1 lens table 4 in text.md |
| f_e4 | focal length, element 4, surfaces 7 to 8 |  | -10.148 | mm | 0.0812 | printed | lens table of Embodiment 1 lens table 4 in text.md |
| f_e5 | focal length, element 5, surfaces 9 to 10 |  | 13.275 | mm | 0.106 | printed | lens table of Embodiment 1 lens table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the text puts it 1.3206 mm in front of surface 3.
- The table does not name the wavelength of its indexes. They are those of calcium fluoride and
  fused silica at the i line (365 nm), where the patent also shows the spherical aberration and
  distortion.
