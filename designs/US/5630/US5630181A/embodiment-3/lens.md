# Camera lens, 11 elements, 39.008 mm, f/4.54

- lens: US5630181A/embodiment-3
- source: US5630181A
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 39.008
- f_number: 4.54
- half_field_deg: 29.21
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Variable focal length optical system". It has 11
elements with spherical surfaces only. The focal length is 39.008 mm at f/4.54, with a half field of
29.21 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.21 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.8824 | 4.291 | 1.48749 / 70.45 | element 1 |
| 2 | -41.6032 | 1.388 | 1.84666 / 23.83 | element 2 |
| 3 | -69.794 | 2.1456 | air |  |
| 4 | -32.6638 | 1.01 | 1.835 / 42.97 | element 3 |
| 5 | 19.4609 | 1.01 | air |  |
| 6 | 18.844 | 2.651 | 1.80518 / 25.46 | element 4 |
| 7 | -56.2625 | 0.505 | air |  |
| 8 | -22.0164 | 1.01 | 1.835 / 43.97 | element 5 |
| 9 | -141.5164 | 4.2449 | air |  |
| 10 | -2309.8481 | 2.019 | 1.48749 / 70.45 | element 6 |
| 11 | -20.0017 | 2.6968 | air |  |
| 12 | infinity | 2.272 | air | stop |
| 13 | 29.1795 | 4.418 | 1.48749 / 70.45 | element 7 |
| 14 | -11.3672 | 1.262 | 1.84666 / 23.83 | element 8 |
| 15 | -19.6237 | 17.4965 | air |  |
| 16 | -48.891 | 3.408 | 1.84666 / 23.83 | element 9 |
| 17 | -19.7867 | 1.704 | air |  |
| 18 | -22.423 | 1.262 | 1.835 / 43.97 | element 10 |
| 19 | -81.3421 | 4.039 | air |  |
| 20 | -14.8022 | 1.515 | 1.7725 / 49.61 | element 11 |
| 21 | -65.9694 | 7.929062 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 39.0084 | mm | 0.156 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 7.9519 | mm | 0.0318 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 3, 9, 11, 15 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
