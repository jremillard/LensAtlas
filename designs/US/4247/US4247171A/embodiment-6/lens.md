# Camera lens, 7 elements, 1 mm, f/1.4

- lens: US4247171A/embodiment-6
- source: US4247171A
- example: Embodiment 6, in text.md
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
- Stop: 0.155515 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.71382 | 0.11021 | 1.7725 / 49.6 | element 1 |
| 2 | 3.17163 | 0.00186 | air |  |
| 3 | 0.47532 | 0.07913 | 1.6935 / 53.2 | element 2 |
| 4 | 0.73881 | 0.02172 | air |  |
| 5 | 1.13281 | 0.05571 | 1.6398 / 34.5 | element 3 |
| 6 | 0.30363 | 0.31103 | air |  |
| 7 | -0.31306 | 0.02546 | 1.7552 / 27.5 | element 4 |
| 8 | -2.45071 | 0.11342 | 1.7725 / 49.6 | element 5 |
| 9 | -0.50322 | 0.00403 | air |  |
| 10 | -1.91013 | 0.09047 | 1.7725 / 49.6 | element 6 |
| 11 | -0.55847 | 0.00291 | air |  |
| 12 | 2.67471 | 0.05304 | 1.7725 / 49.6 | element 7 |
| 13 | -4.23175 | 0.708113 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 6 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.70815 | mm | 0.006 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- The entrance pupil lies 0.50343 behind the first surface.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is in the air gap between the two negative doublets. The middle of the
  space is taken.
