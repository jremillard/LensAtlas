# Camera lens, 9 elements, 25 mm, f/1.81

- lens: US9690072B2/example-2
- source: US9690072B2
- example: Example 2, in text.md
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
| 2 | 248.57 | 5.55389 |
| 3 | 123.74 | 8.60778 |

The spaces d change between the positions. Their numbers are those of the surface before them.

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
| 14 | -68.615 | d14 | air |  |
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
| f_1 | focal length | position 1 | 25 | mm | 0.1 | printed | lens table of Example 2 in text.md |
| magnification_2 | magnification | position 2 | -0.1 |  | 0.001 | printed | lens table of Example 2 in text.md |
| magnification_3 | magnification | position 3 | -0.2 |  | 0.002 | printed | lens table of Example 2 in text.md |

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
