# Camera lens, 6 elements, 100 mm, f/2.8

- lens: US4429958A/embodiment-2
- source: US4429958A
- example: Embodiment 2, in text.md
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
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.98 | 7.48 | 1.7883 / 47.3 | element 1 |
| 2 | 62.04 | 3 | air |  |
| 3 | -338 | 3.21 | 1.74 / 28.3 | element 2 |
| 4 | 35.64 | 4.01 | air |  |
| 5 | 46.34 | 6.81 | 1.7856 / 42.8 | element 3 |
| 6 | -59.05 | 2.57 | 1.74 / 37.5 | element 4 |
| 7 | 228.4 | 7.03 | air | stop |
| 8 | 178.4 | 4.5 | 1.6645 / 35.8 | element 5 |
| 9 | -125.9 | 12.61 | air |  |
| 10 | -22.05 | 2.35 | 1.7856 / 42.8 | element 6 |
| 11 | -32.74 | 47.237426 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
