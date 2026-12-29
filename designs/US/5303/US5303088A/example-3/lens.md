# Camera lens, 7 elements, 87.78 mm, f/4.5

- lens: US5303088A/example-3
- source: US5303088A
- example: Example 3, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 87.78
- f_number: 4.5
- half_field_deg: 29
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Retrofocus type lens". It has 7 elements
with spherical surfaces only. The focal length is 87.78 mm at f/4.5, with a half field of 29
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 104.161 | 3.5 | 1.60311 / 60.7 | element 1 |
| 2 | 45.834 | 5.86 | air |  |
| 3 | 91.368 | 6.9 | 1.74077 / 27.8 | element 2 |
| 4 | -439.23 | 0.2 | air |  |
| 5 | 126.922 | 2.5 | 1.713 / 53.8 | element 3 |
| 6 | 32.094 | 42.04 | air |  |
| 7 | infinity | 12.64 | air | stop |
| 8 | 50.938 | 7 | 1.51633 / 64.2 | element 4 |
| 9 | 76.7 | 13.84 | air |  |
| 10 | -140.254 | 2.5 | 1.834 / 37.2 | element 5 |
| 11 | 65.243 | 11.37 | 1.51633 / 64.2 | element 6 |
| 12 | -55.187 | 0.2 | air |  |
| 13 | 211.026 | 8.47 | 1.51633 / 64.2 | element 7 |
| 14 | -74.62 | 185.305712 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 87.78 | mm | 0.351 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
