# Camera lens, 8 elements, 78.93 mm, f/4.5

- lens: US5303088A/example-7
- source: US5303088A
- example: Example 7, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 78.93
- f_number: 4.5
- half_field_deg: 31.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Retrofocus type lens". It has 8 elements
with spherical surfaces only. The focal length is 78.93 mm at f/4.5, with a half field of 31.6
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 110.66 | 3.5 | 1.713 / 53.8 | element 1 |
| 2 | 48.636 | 5.97 | air |  |
| 3 | 82.367 | 10.48 | 1.51742 / 52.4 | element 2 |
| 4 | -189.661 | 0.18 | air |  |
| 5 | 140.095 | 2.5 | 1.7725 / 49.6 | element 3 |
| 6 | 23.552 | 7.55 | 1.80518 / 25.4 | element 4 |
| 7 | 31.533 | 41.81 | air |  |
| 8 | infinity | 18.23 | air | stop |
| 9 | 51.71 | 7 | 1.51633 / 64.2 | element 5 |
| 10 | 88.486 | 11.85 | air |  |
| 11 | -239.017 | 2.5 | 1.834 / 37.2 | element 6 |
| 12 | 56.551 | 12.29 | 1.51633 / 64.2 | element 7 |
| 13 | -59.084 | 0.2 | air |  |
| 14 | 198.283 | 7.96 | 1.51633 / 64.2 | element 8 |
| 15 | -88.221 | 186.084966 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 78.93 | mm | 0.316 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
