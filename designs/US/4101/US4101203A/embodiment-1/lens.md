# Camera lens, 7 elements, 100 mm, f/1.4

- lens: US4101203A/embodiment-1
- source: US4101203A
- example: Embodiment 1, in text.md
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
- Stop: 13.8805 behind surface 5, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.953 | 7.427 | 1.80741 / 31.6 | element 1 |
| 2 | 264.66 | 0.608 | air |  |
| 3 | 49.684 | 16.358 | 1.689 / 49.2 | element 2 |
| 4 | -5214.5 | 3.916 | 1.70055 / 30.1 | element 3 |
| 5 | 30.864 | 27.761 | air |  |
| 6 | -31.646 | 2.783 | 1.74 / 28.3 | element 4 |
| 7 | infinity | 11.931 | 1.788 / 45.7 | element 5 |
| 8 | -56.734 | 0.293 | air |  |
| 9 | -176.34 | 8.627 | 1.765 / 46.3 | element 6 |
| 10 | -57.207 | 0.303 | air |  |
| 11 | 426.44 | 5.201 | 1.72 / 50.2 | element 7 |
| 12 | -159.93 | 71.942622 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 72.05 | mm | 0.288 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is between the second and the third lens group. The middle of the
  space is taken.
