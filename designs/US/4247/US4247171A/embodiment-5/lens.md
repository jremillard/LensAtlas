# Camera lens, 7 elements, 1 mm, f/1.4

- lens: US4247171A/embodiment-5
- source: US4247171A
- example: Embodiment 5, in text.md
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
- Stop: 0.15849 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.67273 | 0.11077 | 1.7859 / 44.2 | element 1 |
| 2 | 2.54888 | 0.0025 | air |  |
| 3 | 0.4678 | 0.09273 | 1.6935 / 53.2 | element 2 |
| 4 | 0.71105 | 0.02617 | air |  |
| 5 | 0.9654 | 0.02965 | 1.6727 / 32.1 | element 3 |
| 6 | 0.30026 | 0.31698 | air |  |
| 7 | -0.32495 | 0.02946 | 1.80518 / 25.4 | element 4 |
| 8 | 2.45538 | 0.11911 | 1.8061 / 40.9 | element 5 |
| 9 | -0.56359 | 0.01209 | air |  |
| 10 | -1.68509 | 0.08782 | 1.8061 / 40.9 | element 6 |
| 11 | -0.56275 | 0.00187 | air |  |
| 12 | 2.35652 | 0.0641 | 1.8061 / 40.9 | element 7 |
| 13 | -3.15896 | 0.69728 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.69729 | mm | 0.006 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- The entrance pupil lies 0.51761 behind the first surface.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is in the air gap between the two negative doublets. The middle of the
  space is taken.
