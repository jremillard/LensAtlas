# Camera lens, 5 elements, 48.25 mm, f/4

- lens: US4668054A/long-focal-length
- source: US4668054A
- example: state of long focal length in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 48.25
- f_number: 4
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Vari-focal photographic lens system of
lens group exchange type". It has 5 elements with spherical surfaces only. The focal length is 48.25
mm at f/4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.784 | 3.6 | 1.7725 / 49.7 | element 1 |
| 2 | 31.9 | 1.97 | air |  |
| 3 | -57.494 | 1 | 1.7847 / 26.2 | element 2 |
| 4 | 24.607 | 2.8 | air |  |
| 5 | 28.691 | 3.72 | 1.8061 / 41 | element 3 |
| 6 | -49.393 | 3.18 | air |  |
| 7 | infinity | 7.63 | air | stop |
| 8 | -8.93 | 1 | 1.50137 / 56.4 | element 4 |
| 9 | -12.917 | 4.1 | air |  |
| 10 | -20.157 | 1.5 | 1.50137 / 56.4 | element 5 |
| 11 | -20.952 | 18.56395 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 48.25 | mm | 0.193 | printed | state of long focal length in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens gets its two focal lengths by exchanging a group: the lens elements between the front
  part and the last element are different in the two states. The two states are separate files.
- The stop is a row of its own here.
- The table was read by an AI from the text of the patent and traced before it was taken.
