# Camera lens, 11 elements, 39 mm, f/4.46

- lens: US5630181A/embodiment-1
- source: US5630181A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 39
- f_number: 4.46
- half_field_deg: 29.06
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Variable focal length optical system". It has 11
elements with spherical surfaces only. The focal length is 39 mm at f/4.46, with a half field of
29.06 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.06 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.0694 | 4.039 | 1.48749 / 70.45 | element 1 |
| 2 | -42.2262 | 1.388 | 1.86074 / 23.01 | element 2 |
| 3 | -68.7414 | 2.1456 | air |  |
| 4 | -31.696 | 1.01 | 1.835 / 42.97 | element 3 |
| 5 | 22.2335 | 0.884 | air |  |
| 6 | 19.5737 | 2.903 | 1.80518 / 25.46 | element 4 |
| 7 | -62.2141 | 0.631 | air |  |
| 8 | -22.2485 | 1.01 | 1.835 / 43.97 | element 5 |
| 9 | -195.8156 | 4.3122 | air |  |
| 10 | 1264.136 | 2.146 | 1.5168 / 64.1 | element 6 |
| 11 | -20.9008 | 2.6296 | air |  |
| 12 | infinity | 2.272 | air | stop |
| 13 | 27.9508 | 4.418 | 1.5168 / 64.1 | element 7 |
| 14 | -11.9936 | 1.262 | 1.84666 / 23.83 | element 8 |
| 15 | -22.8355 | 17.4446 | air |  |
| 16 | -48.8629 | 3.229 | 1.84666 / 23.83 | element 9 |
| 17 | -19.3572 | 1.239 | air |  |
| 18 | -23.4 | 1.262 | 1.8042 / 46.51 | element 10 |
| 19 | -78.0116 | 4.236 | air |  |
| 20 | -14.3676 | 1.515 | 1.8042 / 46.51 | element 11 |
| 21 | -72.2972 | 7.922291 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 39.0002 | mm | 0.156 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 7.9516 | mm | 0.0318 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 3, 9, 11, 15 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
