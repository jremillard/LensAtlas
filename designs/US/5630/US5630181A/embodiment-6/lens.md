# Camera lens, 11 elements, 39 mm, f/4.54

- lens: US5630181A/embodiment-6
- source: US5630181A
- example: Embodiment 6, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 39
- f_number: 4.54
- half_field_deg: 29
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Variable focal length optical system". It has 11
elements with spherical surfaces only. The focal length is 39 mm at f/4.54, with a half field of 29
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.0718 | 4.292 | 1.48749 / 70.41 | element 1 |
| 2 | -41.5924 | 1.389 | 1.84666 / 23.82 | element 2 |
| 3 | -70.1285 | 1.515 | air |  |
| 4 | -37.8468 | 1.01 | 1.80411 / 46.54 | element 3 |
| 5 | 24.5915 | 1.01 | air |  |
| 6 | 18.9446 | 2.651 | 1.80458 / 25.5 | element 4 |
| 7 | -124.5855 | 0.758 | air |  |
| 8 | -21.4527 | 1.01 | 1.80411 / 46.54 | element 5 |
| 9 | 3981.5402 | 4.3642 | air |  |
| 10 | -402.4306 | 2.02 | 1.5168 / 64.2 | element 6 |
| 11 | -18.7015 | 2.5795 | air |  |
| 12 | infinity | 1.136 | air | stop |
| 13 | 23.7524 | 4.166 | 1.48749 / 70.41 | element 7 |
| 14 | -12.0033 | 1.263 | 1.84666 / 23.82 | element 8 |
| 15 | -22.7267 | 16.5814 | air |  |
| 16 | -54.499 | 3.409 | 1.84666 / 23.82 | element 9 |
| 17 | -18.7464 | 1.199 | air |  |
| 18 | -21.7131 | 1.263 | 1.84042 / 43.35 | element 10 |
| 19 | -91.7206 | 4.482 | air |  |
| 20 | -13.4814 | 1.515 | 1.80411 / 46.54 | element 11 |
| 21 | -46.4045 | 7.958478 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 39 | mm | 0.156 | printed | lens table of Embodiment 6 in text.md |
| bf | paraxial focus from the last surface of the table |  | 7.9576 | mm | 0.0318 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 3, 9, 11, 15 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
