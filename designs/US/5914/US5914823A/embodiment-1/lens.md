# Camera lens, 7 elements, 25.75 mm, f/2.5

- lens: US5914823A/embodiment-1
- source: US5914823A
- example: Embodiment 1, in text.md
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
- Stop: 25 behind surface 2, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.25 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.6687 | 10 | 1.47454 | element 1 |
| 2 | 10.5512 | 26.3689 | air |  |
| 3 | 212.6157 | 3.72 | 1.44491 | element 2 |
| 4 | -17.9567 | 0.1 | air |  |
| 5 | 17.2749 | 5.0841 | 1.44491 | element 3 |
| 6 | -17.7102 | 0.75 | air |  |
| 7 | -14.0756 | 1 | 1.47454 | element 4 |
| 8 | 8.164 | 0 | air |  |
| 9 | 8.164 | 8.386 | 1.44491 | element 5 |
| 10 | -11.8778 | 0.9999 | air |  |
| 11 | -12.4212 | 1 | 1.47454 | element 6 |
| 12 | 10.6415 | 1 | air |  |
| 13 | 11.8335 | 4.0417 | 1.44491 | element 7 |
| 14 | -1764.3175 | 2 | air |  |
| 15 | infinity | 2.55 | 1.47454 |  |
| 16 | infinity | 11.9851 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25.75 | mm | 0.103 | printed | lens table of Embodiment 1 in text.md |
| f_g1 | focal length, first group, surfaces 1 to 4 |  | 52.551 | mm | 0.42 | printed | lens table of Embodiment 1 in text.md |
| f_g2 | focal length, second group, surfaces 5 to 10 |  | 22.391 | mm | 0.179 | printed | lens table of Embodiment 1 in text.md |
| f_g3 | focal length, third group, surfaces 11 to 14 |  | -23.624 | mm | 0.189 | printed | lens table of Embodiment 1 in text.md |
| f_e3 | focal length, element 3, surfaces 5 to 6 |  | 20.542 | mm | 0.164 | printed | lens table of Embodiment 1 in text.md |
| f_e4 | focal length, element 4, surfaces 7 to 8 |  | -10.765 | mm | 0.0861 | printed | lens table of Embodiment 1 in text.md |
| f_e5 | focal length, element 5, surfaces 9 to 10 |  | 12.509 | mm | 0.1 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the text puts it 1.3689 mm in front of surface 3.
- The table does not name the wavelength of its indexes. They are those of calcium fluoride and
  fused silica at the i line (365 nm), where the patent also shows the spherical aberration and
  distortion.
