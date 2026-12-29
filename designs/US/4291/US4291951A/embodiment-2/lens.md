# Camera lens, 10 elements, 100 mm, f/2.8

- lens: US4291951A/embodiment-2
- source: US4291951A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 41.45
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Compact type retrofocus lens". It has 10
elements with spherical surfaces only. The focal length is 100 mm at f/2.8, with a half field of
41.45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 4.495 behind surface 10, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.45 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 187.01 | 17.69 | 1.60311 / 60.7 | element 1 |
| 2 | 789.96 | 0.61 | air |  |
| 3 | 176.1 | 5.72 | 1.62004 / 36.3 | element 2 |
| 4 | 47.101 | 19.57 | air |  |
| 5 | 139.77 | 9.28 | 1.63636 / 35.4 | element 3 |
| 6 | 380.28 | 5.52 | air |  |
| 7 | 495.58 | 3.68 | 1.6968 / 55.5 | element 4 |
| 8 | 53.296 | 9.68 | air |  |
| 9 | 98.962 | 52.47 | 1.7552 / 27.5 | element 5 |
| 10 | -305.7 | 8.99 | air |  |
| 11 | 808.23 | 3.68 | 1.6172 / 54 | element 6 |
| 12 | 102.01 | 17.9 | 1.713 / 53.9 | element 7 |
| 13 | -80.863 | 4.45 | air |  |
| 14 | -91.034 | 4.09 | 1.80518 / 25.4 | element 8 |
| 15 | 161.11 | 3.85 | air |  |
| 16 | -334.36 | 10.83 | 1.713 / 53.9 | element 9 |
| 17 | -78.922 | 0.41 | air |  |
| 18 | -553.61 | 10.46 | 1.713 / 53.9 | element 10 |
| 19 | -127.5 | 152.739305 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 152.7 | mm | 0.611 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is in front of the cemented lens. The middle of the space is taken.
