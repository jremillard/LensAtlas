# Camera lens, 9 elements, 25 mm, f/1.81

- lens: US9690072B2/example-4
- source: US9690072B2
- example: Example 4, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 25
- f_number: 1.81
- half_field_deg: 17.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ricoh Company, Ltd. from the patent "Image forming lens and image capturing
device". It has 9 elements with spherical surfaces only. The focal length is 25 mm at f/1.81, with a
half field of 17.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 150 | 1.4 | 1.60342 / 38.03 | element 1 |
| 2 | 17.575 | 5.62 | air |  |
| 3 | 26.712 | 4.39 | 1.83481 / 42.72 | element 2 |
| 4 | -47.19 | 0.2 | air |  |
| 5 | 16.624 | 4.21 | 1.834 / 37.16 | element 3 |
| 6 | 26.327 | 1.58 | air |  |
| 7 | 992.053 | 1 | 1.69895 / 30.13 | element 4 |
| 8 | 12.801 | 3 | air |  |
| 9 | infinity | 5.51 | air | stop |
| 10 | -26.208 | 1.2 | 1.69895 / 30.13 | element 5 |
| 11 | 21.482 | 6.22 | 1.59522 / 67.73 | element 6 |
| 12 | -22.079 | 0.2 | air |  |
| 13 | 38.009 | 4 | 1.788 / 47.37 | element 7 |
| 14 | -48.372 | 3.3 | air |  |
| 15 | 34.135 | 1.59 | 1.60342 / 38.03 | element 8 |
| 16 | 14.848 | 0.69 | air |  |
| 17 | 18.204 | 3.26 | 1.788 / 47.37 | element 9 |
| 18 | 42.236 | 10.87 | air |  |
| 19 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 20 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25 | mm | 0.1 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
