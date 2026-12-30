# Camera lens, 11 elements, 100 mm, f/3.6

- lens: US6246833B1/example-7
- source: US6246833B1
- example: Example 7, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 100
- f_number: 3.6
- half_field_deg: 12.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Photographic lens and photographing
apparatus having the same". It has 11 elements with spherical surfaces only. The focal length is 100
mm at f/3.6, with a half field of 12.2 degrees. The table gives it focused at infinity and at 2 near
distances, to a magnification of -1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d6 | d11 | d12 | d18 |
|---|---|---|---|---|---|
| 1 | infinity | 2.991 | 21.473 | 26.651 | 11.902 |
| 2 | 257.77 | 13.545 | 10.92 | 14.791 | 23.763 |
| 3 | 162.95 | 22.894 | 1.571 | 4.774 | 33.78 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 122.257 | 3.34 | 1.60311 / 60.7 | element 1 |
| 2 | -176.527 | 0.1 | air |  |
| 3 | 47.907 | 1.52 | 1.80518 / 25.4 | element 2 |
| 4 | 25.369 | 0.86 | air |  |
| 5 | 26.095 | 6.44 | 1.6779 / 55.3 | element 3 |
| 6 | 1030.958 | d6 | air |  |
| 7 | -179.096 | 1.2 | 1.81554 / 44.4 | element 4 |
| 8 | 44.569 | 2.33 | air |  |
| 9 | -4713.562 | 1.2 | 1.62041 / 60.3 | element 5 |
| 10 | 34.35 | 3.3 | 1.84666 / 23.8 | element 6 |
| 11 | 129.691 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | -151.066 | 3 | 1.744 / 44.8 | element 7 |
| 14 | -49.607 | 0.1 | air |  |
| 15 | 34.756 | 7.2 | 1.744 / 44.8 | element 8 |
| 16 | -49.328 | 0.1 | air |  |
| 17 | -47.984 | 1.2 | 1.6727 / 32.1 | element 9 |
| 18 | 27.217 | d18 | air |  |
| 19 | -34.203 | 1.2 | 1.883 / 40.8 | element 10 |
| 20 | -64.514 | 0.15 | air |  |
| 21 | 132.41 | 6.26 | 1.803 / 46.7 | element 11 |
| 22 | -118.235 | 57.250837 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Example 7 in text.md |
| magnification_2 | magnification | position 2 | -0.5 |  | 0.005 | printed | lens table of Example 7 in text.md |
| magnification_3 | magnification | position 3 | -1 |  | 0.01 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The spaces after surface 6, 11, 12, 18 of the patent change with the object distance. The table
  gives all printed settings.
- The object distance of the near settings is not printed. It was calculated so that the image falls
  on the image plane, and the printed magnification then follows.
