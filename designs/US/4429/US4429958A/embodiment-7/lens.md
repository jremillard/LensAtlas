# Camera lens, 5 elements, 100 mm, f/2.8

- lens: US4429958A/embodiment-7
- source: US4429958A
- example: Embodiment 7, in text.md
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
| 1 | 28.95 | 7.79 | 1.72 / 50.3 | element 1 |
| 2 | 90.54 | 2.7 | air |  |
| 3 | -131.3 | 2.65 | 1.7552 / 27.5 | element 2 |
| 4 | 46.42 | 6.5 | air |  |
| 5 | 58.51 | 10.98 | 1.6676 / 42 | element 3 |
| 6 | -70.86 | 17.49 | air | stop |
| 7 | -19.45 | 2.64 | 1.72 / 50.3 | element 4 |
| 8 | -24.79 | 1.49 | air |  |
| 9 | -40 | 3.34 | 1.72 / 50.3 | element 5 |
| 10 | -55.87 | 45.491885 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
