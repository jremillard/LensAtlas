# Camera lens, 7 elements, 100 mm, f/1.8

- lens: US4182550A/embodiment-3
- source: US4182550A
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.8
- half_field_deg: 26
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Modified gauss type lens system".
It has 7 elements with spherical surfaces only. The focal length is 100 mm at f/1.8, with a half
field of 26 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 10 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 26.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 117.07 | 8.99 | 1.7885 / 45.7 | element 1 |
| 2 | 1226.07 | 0.36 | air |  |
| 3 | 44.18 | 8.02 | 1.807 / 39.8 | element 2 |
| 4 | 72.96 | 3.1 | air |  |
| 5 | 100.86 | 2.79 | 1.7174 / 29.4 | element 3 |
| 6 | 34.49 | 20 | air |  |
| 7 | -36.5 | 3.01 | 1.74 / 28.3 | element 4 |
| 8 | 704.64 | 12.01 | 1.7883 / 47.3 | element 5 |
| 9 | -64.77 | 0.35 | air |  |
| 10 | -167.88 | 6.2 | 1.7885 / 45.7 | element 6 |
| 11 | -69.8 | 0.33 | air |  |
| 12 | -4791.6 | 5 | 1.781 / 44.5 | element 7 |
| 13 | -112.46 | 79.805749 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 79.8 | mm | 0.319 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
