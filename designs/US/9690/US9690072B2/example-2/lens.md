# Camera lens, 9 elements, 25 mm, f/1.81

- lens: US9690072B2/example-2
- source: US9690072B2
- example: Example 2, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 25
- f_number: 1.81
- half_field_deg: 17.75
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ricoh Company, Ltd. from the patent "Image forming lens and image capturing
device". It has 9 elements with spherical surfaces only. The focal length is 25 mm at f/1.81, with a
half field of 17.75 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.608 | 1.4 | 1.62004 / 36.26 | element 1 |
| 2 | 17.839 | 6.04 | air |  |
| 3 | 27.398 | 4.36 | 1.83481 / 42.72 | element 2 |
| 4 | -52.201 | 0.2 | air |  |
| 5 | 17.177 | 4.52 | 1.834 / 37.16 | element 3 |
| 6 | 24.578 | 1.59 | air |  |
| 7 | 992.053 | 1 | 1.64769 / 33.79 | element 4 |
| 8 | 12.832 | 3 | air |  |
| 9 | infinity | 3.5 | air | stop |
| 10 | -25.329 | 1.74 | 1.74077 / 27.79 | element 5 |
| 11 | 20.762 | 8 | 1.6968 / 55.53 | element 6 |
| 12 | -23.76 | 0.51 | air |  |
| 13 | 38.272 | 3.59 | 1.788 / 47.37 | element 7 |
| 14 | -68.615 | 2.5 | air |  |
| 15 | 49.937 | 1.25 | 1.64769 / 33.79 | element 8 |
| 16 | 17.564 | 0.64 | air |  |
| 17 | 22.309 | 3.36 | 1.788 / 47.37 | element 9 |
| 18 | 120.682 | 12.55 | air |  |
| 19 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 20 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25 | mm | 0.1 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 14 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
