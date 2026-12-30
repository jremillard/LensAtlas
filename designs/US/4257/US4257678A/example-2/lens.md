# Camera lens, 6 elements, 1 mm, f/2.8

- lens: US4257678A/example-2
- source: US4257678A
- example: Example 2, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.8
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Wide angle photographic lens". It has 6
elements with spherical surfaces only. The focal length is 1 mm at f/2.8, with a half field of 32
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.107 behind surface 5, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.7606 | 0.0507 | 1.58313 / 59.4 | element 1 |
| 2 | 0.4085 | 0.4414 | air |  |
| 3 | 1.0123 | 0.2048 | 1.8061 / 40.9 | element 2 |
| 4 | -0.54 | 0.0563 | 1.61293 / 37 | element 3 |
| 5 | 8.9289 | 0.214 | air |  |
| 6 | -0.5269 | 0.0421 | 1.7552 / 27.5 | element 4 |
| 7 | 2.7839 | 0.0225 | air |  |
| 8 | -1.7639 | 0.08 | 1.6935 / 53.2 | element 5 |
| 9 | -0.4769 | 0.0042 | air |  |
| 10 | 8.6391 | 0.0676 | 1.7725 / 49.6 | element 6 |
| 11 | -1.2443 | 1.124472 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 1.1246 | mm | 0.006 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
