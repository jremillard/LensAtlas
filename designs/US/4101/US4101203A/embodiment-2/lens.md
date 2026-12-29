# Camera lens, 7 elements, 100 mm, f/1.4

- lens: US4101203A/embodiment-2
- source: US4101203A
- example: Embodiment 2, in text.md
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
- Stop: 13.931 behind surface 5, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.858 | 7.722 | 1.7545 / 32.8 | element 1 |
| 2 | 290.02 | 0.476 | air |  |
| 3 | 49.021 | 16.082 | 1.7003 / 47.7 | element 2 |
| 4 | 1946.5 | 3.632 | 1.71736 / 29.4 | element 3 |
| 5 | 30.975 | 27.862 | air |  |
| 6 | -31.524 | 2.511 | 1.733 / 28.2 | element 4 |
| 7 | -1156 | 12.181 | 1.7885 / 45.7 | element 5 |
| 8 | -56.457 | 0.293 | air |  |
| 9 | -155.81 | 8.755 | 1.7885 / 45.7 | element 6 |
| 10 | -56.49 | 0.303 | air |  |
| 11 | 346.23 | 5.2 | 1.72 / 50.2 | element 7 |
| 12 | -181.72 | 72.181816 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 72.18 | mm | 0.289 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is between the second and the third lens group. The middle of the
  space is taken.
