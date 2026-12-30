# Camera lens, 11 elements, 51 mm, f/1.83

- lens: US6747817B2/example-3
- source: US6747817B2
- example: Example 3, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 51
- f_number: 1.83
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Corporation from the patent "Macro lens, and camera comprising the same".
It has 11 elements with spherical surfaces only. The focal length is 51 mm at f/1.83. The table
gives it focused at infinity and at 2 near distances, to a magnification of -0.54.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | object distance | d8 | d17 | d22 |
|---|---|---|---|---|
| 1 | infinity | 5.57 | 0.5 | 35.19 |
| 2 | 525.4 | 5.55 | 2.09 | 39.41 |
| 3 | 112.95 | 5.18 | 8.17 | 59.67 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -37.956 | 1.52 | 1.64769 / 33.79 | element 1 |
| 2 | -83.532 | 1 | air |  |
| 3 | -534.319 | 4.08 | 1.7725 / 49.6 | element 2 |
| 4 | -51.466 | 0.1 | air |  |
| 5 | 42.553 | 5.08 | 1.72916 / 54.68 | element 3 |
| 6 | -171439725.185 | 0.1 | air |  |
| 7 | 25.634 | 2.8 | 1.52249 / 59.84 | element 4 |
| 8 | 31.696 | d8 | air |  |
| 9 | -296.224 | 1.3 | 1.59551 / 39.24 | element 5 |
| 10 | 20.553 | 3.13 | air |  |
| 11 | infinity | 3.08 | air | stop |
| 12 | -21.557 | 1.35 | 1.58144 / 40.75 | element 6 |
| 13 | 102.583 | 1.21 | air |  |
| 14 | -308.613 | 4.5 | 1.497 / 81.54 | element 7 |
| 15 | -30.433 | 0.3 | air |  |
| 16 | 53.387 | 4.51 | 1.7725 / 49.6 | element 8 |
| 17 | -61.253 | d17 | air |  |
| 18 | 116624.465 | 1.38 | 1.51742 / 52.43 | element 9 |
| 19 | 36.25 | 1.94 | air |  |
| 20 | 83.298 | 1.2 | 1.76182 / 26.52 | element 10 |
| 21 | 38.827 | 4.19 | 1.741 / 52.64 | element 11 |
| 22 | -61.075 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51 | mm | 0.204 | printed | lens table of Example 3 in text.md |
| magnification_2 | magnification | position 2 | -0.1 |  | 0.0011 | printed | lens table of Example 3 in text.md |
| magnification_3 | magnification | position 3 | -0.52 |  | 0.025 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The spaces after surface 8, 17 of the patent change with the object distance. The table gives all
  printed settings.
- The object distance of the near settings is not printed. It was calculated so that the image falls
  on the image plane, and the printed magnification then follows.
