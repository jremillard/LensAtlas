# Camera lens, 7 elements, 1 mm, f/1.4

- lens: US4247171A/embodiment-4
- source: US4247171A
- example: Embodiment 4, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.4
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Compact photographic lens with large
aperture". It has 7 elements with spherical surfaces only. The focal length is 1 mm at f/1.4, with a
half field of 23 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.158675 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.83165 | 0.10096 | 1.7725 / 49.6 | element 1 |
| 2 | 4.40109 | 0.00116 | air |  |
| 3 | 0.46114 | 0.11126 | 1.6935 / 53.2 | element 2 |
| 4 | 0.69357 | 0.02751 | air |  |
| 5 | 1.02753 | 0.02965 | 1.64769 / 33.8 | element 3 |
| 6 | 0.3104 | 0.31735 | air |  |
| 7 | -0.32894 | 0.02946 | 1.76182 / 26.6 | element 4 |
| 8 | -1.81462 | 0.11887 | 1.7725 / 49.6 | element 5 |
| 9 | -0.53568 | 0.00159 | air |  |
| 10 | -2.17795 | 0.0917 | 1.7725 / 49.6 | element 6 |
| 11 | -0.57924 | 0.0008 | air |  |
| 12 | 2.31356 | 0.0554 | 1.7725 / 49.6 | element 7 |
| 13 | -5.10137 | 0.704643 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.70463 | mm | 0.006 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- The entrance pupil lies 0.5183 behind the first surface.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is in the air gap between the two negative doublets. The middle of the
  space is taken.
