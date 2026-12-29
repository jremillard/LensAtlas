# Camera lens, 5 elements, 100 mm, f/3.5

- lens: US4429958A/embodiment-6
- source: US4429958A
- example: Embodiment 6, in text.md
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
| 1 | 26.8 | 7.28 | 1.7003 / 47.7 | element 1 |
| 2 | 85.96 | 1.75 | air |  |
| 3 | -123.5 | 2.65 | 1.7552 / 27.5 | element 2 |
| 4 | 41.47 | 5.65 | air |  |
| 5 | 60.59 | 10.96 | 1.7015 / 41.2 | element 3 |
| 6 | -66.15 | 17.58 | air | stop |
| 7 | -18.65 | 2.64 | 1.72 / 50.3 | element 4 |
| 8 | -23.54 | 1.49 | air |  |
| 9 | -41.67 | 3.33 | 1.72 / 50.3 | element 5 |
| 10 | -60.93 | 47.455949 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
