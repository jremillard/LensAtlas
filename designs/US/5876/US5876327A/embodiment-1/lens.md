# Camera lens for endoscopes, 5 elements, 18.899 mm

- lens: US5876327A/embodiment-1
- source: US5876327A
- example: Embodiment 1 in text.md
- type: camera lens for endoscopes
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.899
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens for endoscopes by Olympus Optical Co., Ltd. from the patent "Imaging apparatus for
endoscopes". It has 5 elements with spherical surfaces only. The focal length is 18.899 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.05 | 1.51633 / 64.15 |  |
| 2 | infinity | 9.8 | 1.7725 / 49.6 |  |
| 3 | infinity | 1 | 1.56384 / 60.7 | element 1 |
| 4 | 989 | 1 | air |  |
| 5 | infinity | 1 | air | stop |
| 6 | 25.36 | 3 | 1.72916 / 54.68 | element 2 |
| 7 | -25.92 | 2 | air |  |
| 8 | -10.8433 | 2 | 1.7552 / 27.51 | element 3 |
| 9 | 15.7979 | 1.7 | air |  |
| 10 | -133.5447 | 3 | 1.762 / 40.1 | element 4 |
| 11 | -16.7274 | 2.0394 | air |  |
| 12 | 131.7501 | 2.9674 | 1.72916 / 54.68 | element 5 |
| 13 | -14.4628 | 14 | air |  |
| 14 | infinity | 3.08 | 1.54814 / 45.78 |  |
| 15 | infinity | 0.05 | air |  |
| 16 | infinity | 1.6 | 1.514 / 74 |  |
| 17 | infinity | 1 | air |  |
| 18 | infinity | 0.75 | 1.51633 / 64.15 |  |
| 19 | infinity | 0.96 | air |  |
| 20 | infinity | -0.478638 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.899 | mm | 0.0756 | printed | Embodiment 1 in text.md |
| f_front | focal length of the fixed group | surfaces 6 to 11 | -335.023 | mm | 1.005 | printed | numerical data of embodiment 1 in text.md |
| f_focus | focal length of the focusing group | surfaces 12 to 13 | 18.027 | mm | 0.054 | printed | numerical data of embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens stands behind the eyepiece of an endoscope and forms its picture on the image sensor of a
  video camera.
- Surfaces 1 to 4 are the sealed glass cover, surface 5 is the variable stop, surfaces 6 to 11 are
  the fixed imaging lens group and surfaces 12 to 13 are the focusing group.
- The table gives -335.70 for the focal length of the fixed group, printed -335.023; it is weak, and
  small roundings change it.
- The table was read by an AI from the text of the patent and traced before it was taken.
