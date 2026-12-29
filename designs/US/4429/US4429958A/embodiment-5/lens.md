# Camera lens, 5 elements, 100 mm, f/3.5

- lens: US4429958A/embodiment-5
- source: US4429958A
- example: Embodiment 5, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.5
- half_field_deg: 32.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Relatively wide angle telephoto
type lens system". It has 5 elements with spherical surfaces only. The focal length is 100 mm at
f/3.5, with a half field of 32.5 degrees.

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
| 1 | 27.16 | 7.29 | 1.717 / 47.9 | element 1 |
| 2 | 84.77 | 1.78 | air |  |
| 3 | -127 | 2.65 | 1.7552 / 27.5 | element 2 |
| 4 | 40.93 | 5.72 | air |  |
| 5 | 56.62 | 10.97 | 1.6676 / 42 | element 3 |
| 6 | -64.12 | 17.69 | air | stop |
| 7 | -18.62 | 2.64 | 1.72 / 50.3 | element 4 |
| 8 | -23.56 | 1.49 | air |  |
| 9 | -41.67 | 3.34 | 1.72 / 50.3 | element 5 |
| 10 | -60.4 | 47.079913 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
