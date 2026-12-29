# Camera lens, 7 elements, 1 mm, f/1.2

- lens: US4364643A/embodiment-2
- source: US4364643A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.2
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Large aperture ratio photographic lens". It
has 7 elements with spherical surfaces only. The focal length is 1 mm at f/1.2, with a half field of
23 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.17153 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.87785 | 0.11823 | 1.7725 / 49.6 | element 1 |
| 2 | 6.16969 | 0.00291 | air |  |
| 3 | 0.55216 | 0.10121 | 1.713 / 53.9 | element 2 |
| 4 | 0.89993 | 0.03729 | air |  |
| 5 | 1.69652 | 0.04458 | 1.62004 / 36.3 | element 3 |
| 6 | 0.34887 | 0.34306 | air |  |
| 7 | -0.34887 | 0.02907 | 1.78472 / 25.7 | element 4 |
| 8 | 138.385 | 0.14027 | 1.7725 / 49.6 | element 5 |
| 9 | -0.55565 | 0.00291 | air |  |
| 10 | -2.74235 | 0.10079 | 1.883 / 40.8 | element 6 |
| 11 | -0.68806 | 0.00291 | air |  |
| 12 | 1.80447 | 0.06202 | 1.713 / 53.9 | element 7 |
| 13 | -7.56398 | 0.70782 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the text says that it is between the two hollow surfaces. The middle of the space is taken.
