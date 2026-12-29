# Camera lens, 6 elements, 100 mm, f/2.8

- lens: US4429958A/embodiment-3
- source: US4429958A
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 6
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
type lens system". It has 6 elements with spherical surfaces only. The focal length is 100 mm at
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
| 1 | 29.22 | 7.2 | 1.765 / 50.1 | element 1 |
| 2 | 60.79 | 3.43 | air |  |
| 3 | -194.1 | 2.62 | 1.8052 / 25.4 | element 2 |
| 4 | 51.01 | 5.33 | air |  |
| 5 | 53.15 | 6.69 | 1.7856 / 42.8 | element 3 |
| 6 | -588.3 | 8.57 | air | stop |
| 7 | 319.3 | 3.9 | 1.6398 / 34.6 | element 4 |
| 8 | -112.5 | 11 | air |  |
| 9 | -20.85 | 2.65 | 1.7234 / 37.9 | element 5 |
| 10 | -27.2 | 1.58 | air |  |
| 11 | -33.33 | 2.66 | 1.744 / 44.9 | element 6 |
| 12 | -47.48 | 44.858335 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
