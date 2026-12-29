# Camera lens, 7 elements, 1 mm, f/1.4

- lens: US4247171A/embodiment-1
- source: US4247171A
- example: Embodiment 1, in text.md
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
- Stop: 0.141575 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.75007 | 0.09986 | 1.7725 / 49.6 | element 1 |
| 2 | 4.20556 | 0.00293 | air |  |
| 3 | 0.4629 | 0.09542 | 1.6935 / 53.2 | element 2 |
| 4 | 0.71861 | 0.02597 | air |  |
| 5 | 1.21854 | 0.03392 | 1.64769 / 33.8 | element 3 |
| 6 | 0.31102 | 0.28315 | air |  |
| 7 | -0.33415 | 0.03103 | 1.7552 / 27.5 | element 4 |
| 8 | -2.06167 | 0.12413 | 1.7725 / 49.6 | element 5 |
| 9 | -0.53708 | 0.00334 | air |  |
| 10 | -3.371 | 0.07844 | 1.7725 / 49.6 | element 6 |
| 11 | -0.61324 | 0.00389 | air |  |
| 12 | 2.29693 | 0.0406 | 1.6935 / 53.2 | element 7 |
| 13 | -10.31163 | 0.708686 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.70868 | mm | 0.006 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- The entrance pupil lies 0.48205 behind the first surface.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is in the air gap between the two negative doublets. The middle of the
  space is taken.
