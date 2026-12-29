# Camera lens, 5 elements, 100 mm, f/2.8

- lens: US4429958A/embodiment-1
- source: US4429958A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 32.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Relatively wide angle telephoto
type lens system". It has 5 elements with spherical surfaces only. The focal length is 100 mm at
f/2.8, with a half field of 32.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.42 | 7.33 | 1.7883 / 47.3 | element 1 |
| 2 | 57.95 | 3.53 | air |  |
| 3 | -365.7 | 3.03 | 1.733 / 28.2 | element 2 |
| 4 | 38.11 | 3.94 | air |  |
| 5 | 40.82 | 9.52 | 1.72 / 50.3 | element 3 |
| 6 | 175.1 | 7.29 | air | stop |
| 7 | 126.4 | 4.6 | 1.7755 / 37.9 | element 4 |
| 8 | -229.4 | 12.46 | air |  |
| 9 | -20.87 | 2.1 | 1.744 / 44.9 | element 5 |
| 10 | -30.53 | 47.44366 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
