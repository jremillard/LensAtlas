# Camera lens, 7 elements, 1 mm, f/1.4

- lens: US4247171A/embodiment-3
- source: US4247171A
- example: Embodiment 3, in text.md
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
- Stop: 0.156055 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.68741 | 0.1105 | 1.7725 / 49.6 | element 1 |
| 2 | 3.07017 | 0.00291 | air |  |
| 3 | 0.47148 | 0.0874 | 1.6935 / 53.2 | element 2 |
| 4 | 0.73058 | 0.02162 | air |  |
| 5 | 1.11263 | 0.03488 | 1.64769 / 33.8 | element 3 |
| 6 | 0.30668 | 0.31211 | air |  |
| 7 | -0.33272 | 0.03876 | 1.7552 / 27.5 | element 4 |
| 8 | -3.5065 | 0.12365 | 1.7725 / 49.6 | element 5 |
| 9 | -0.57052 | 0.00388 | air |  |
| 10 | -1.7701 | 0.07741 | 1.7725 / 49.6 | element 6 |
| 11 | -0.57357 | 0.00388 | air |  |
| 12 | 2.25173 | 0.05089 | 1.7725 / 49.6 | element 7 |
| 13 | -3.85449 | 0.703894 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.70388 | mm | 0.006 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- The entrance pupil lies 0.48802 behind the first surface.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is in the air gap between the two negative doublets. The middle of the
  space is taken.
