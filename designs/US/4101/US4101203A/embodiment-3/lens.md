# Camera lens, 7 elements, 100 mm, f/1.4

- lens: US4101203A/embodiment-3
- source: US4101203A
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.4
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Gauss type lens system". It has 7
elements with spherical surfaces only. The focal length is 100 mm at f/1.4, with a half field of 23
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 13.87 behind surface 5, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.431 | 7.382 | 1.80741 / 31.6 | element 1 |
| 2 | 260.54 | 0.628 | air |  |
| 3 | 50.166 | 16.42 | 1.689 / 49.4 | element 2 |
| 4 | infinity | 3.978 | 1.70055 / 30.1 | element 3 |
| 5 | 30.901 | 27.74 | air |  |
| 6 | -31.061 | 2.825 | 1.74 / 28.3 | element 4 |
| 7 | 3617.6 | 11.966 | 1.7885 / 45.7 | element 5 |
| 8 | -54.733 | 0.293 | air |  |
| 9 | -180.6 | 8.526 | 1.765 / 46.3 | element 6 |
| 10 | -57.156 | 0.303 | air |  |
| 11 | 444.09 | 5.2 | 1.717 / 47.9 | element 7 |
| 12 | -167.97 | 72.567275 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 72.56 | mm | 0.29 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is between the second and the third lens group. The middle of the
  space is taken.
