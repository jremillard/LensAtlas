# Camera lens, 6 elements, 100 mm, f/2.8

- lens: US4429958A/embodiment-4
- source: US4429958A
- example: Embodiment 4, in text.md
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
| 1 | 31 | 7.35 | 1.7495 / 50.1 | element 1 |
| 2 | 56.92 | 3.99 | air |  |
| 3 | -113.7 | 2.92 | 1.8052 / 25.4 | element 2 |
| 4 | 93.09 | 6.03 | air |  |
| 5 | 50.42 | 7.3 | 1.6935 / 53.4 | element 3 |
| 6 | -316.2 | 7.03 | air | stop |
| 7 | 227.6 | 3.97 | 1.683 / 32.1 | element 4 |
| 8 | -141.9 | 10.4 | air |  |
| 9 | -25.29 | 2.87 | 1.7755 / 37.9 | element 5 |
| 10 | -33.26 | 5.99 | air |  |
| 11 | -24.51 | 2.86 | 1.744 / 44.9 | element 6 |
| 12 | -36.72 | 39.886736 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
