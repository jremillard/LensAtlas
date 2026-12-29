# Camera lens, 7 elements, 1 mm, f/1.2

- lens: US4364643A/embodiment-1
- source: US4364643A
- example: Embodiment 1, in text.md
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
- Stop: 0.161735 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.84846 | 0.11815 | 1.7725 / 49.6 | element 1 |
| 2 | 6.16873 | 0.00291 | air |  |
| 3 | 0.56128 | 0.08827 | 1.7725 / 49.6 | element 2 |
| 4 | 0.88343 | 0.03832 | air |  |
| 5 | 1.70294 | 0.04842 | 1.62588 / 35.7 | element 3 |
| 6 | 0.35417 | 0.32347 | air |  |
| 7 | -0.3635 | 0.03293 | 1.80518 / 25.4 | element 4 |
| 8 | infinity | 0.14446 | 1.7725 / 49.6 | element 5 |
| 9 | -0.59484 | 0.00291 | air |  |
| 10 | -3.1515 | 0.10072 | 1.883 / 40.8 | element 6 |
| 11 | -0.71025 | 0.00291 | air |  |
| 12 | 2.09424 | 0.06198 | 1.7725 / 49.6 | element 7 |
| 13 | -5.3854 | 0.705609 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the text says that it is between the two hollow surfaces. The middle of the space is taken.
