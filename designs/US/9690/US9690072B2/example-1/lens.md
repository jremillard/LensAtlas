# Camera lens, 9 elements, 25 mm, f/1.81

- lens: US9690072B2/example-1
- source: US9690072B2
- example: Example 1, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 25
- f_number: 1.81
- half_field_deg: 17.75
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ricoh Company, Ltd. from the patent "Image forming lens and image capturing
device". It has 9 elements with spherical surfaces only. The focal length is 25 mm at f/1.81, with a
half field of 17.75 degrees. The table gives it focused at infinity and at 2 near distances, to a
magnification of -0.2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.75 degrees.
- Image plane at the printed distance, the last thickness.

| position | object distance | d14 |
|---|---|---|
| 1 | infinity | 2.5 |
| 2 | 247.7 | 5.36268 |
| 3 | 122.98 | 8.22537 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 124.713 | 1.4 | 1.62004 / 36.26 | element 1 |
| 2 | 18.531 | 5.11 | air |  |
| 3 | 27.57 | 4.43 | 1.83481 / 42.72 | element 2 |
| 4 | -49.616 | 0.2 | air |  |
| 5 | 18.49 | 4.08 | 1.83481 / 42.72 | element 3 |
| 6 | 28.936 | 1.98 | air |  |
| 7 | -150.973 | 1.25 | 1.62004 / 36.26 | element 4 |
| 8 | 13.827 | 4 | air |  |
| 9 | infinity | 2.66 | air | stop |
| 10 | -31.113 | 4.24 | 1.80518 / 25.42 | element 5 |
| 11 | 25.503 | 6.93 | 1.804 / 46.58 | element 6 |
| 12 | -25.503 | 0.2 | air |  |
| 13 | 37.602 | 3.34 | 1.804 / 46.58 | element 7 |
| 14 | -129.435 | d14 | air |  |
| 15 | 70.773 | 1.25 | 1.64769 / 33.79 | element 8 |
| 16 | 18.143 | 0.6 | air |  |
| 17 | 22.865 | 3.37 | 1.804 / 46.58 | element 9 |
| 18 | 156.172 | 12.57 | air |  |
| 19 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 20 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25 | mm | 0.1 | printed | lens table of Example 1 in text.md |
| magnification_2 | magnification | position 2 | -0.1 |  | 0.001 | printed | lens table of Example 1 in text.md |
| magnification_3 | magnification | position 3 | -0.2 |  | 0.002 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 14 of the patent changes with the object distance. The table gives all
  printed settings.
- The object distance of the near settings is not printed. It was calculated so that the image falls
  on the image plane, and the printed magnification then follows.
