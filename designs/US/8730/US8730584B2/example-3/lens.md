# Zoom lens, 21 elements, 71.4 to 196 mm, f/2.9

- lens: US8730584B2/example-3
- source: US8730584B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 71.4 to 196
- f_number: 2.9
- half_field_deg: 16.96 to 6.12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
apparatus provided with same and method for variable magnification using variable magnification
optical system". It has 21 elements with spherical surfaces only. The focal length is 71.4 to 196 mm
at f/2.9, with a half field of 16.96 to 6.12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 23.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d15 | d20 | d22 | d38 |
|---|---|---|---|---|---|---|---|---|
| 1 | 71.4 | 2.9 | 16.965 | 2.089 | 24.923 | 5.167 | 16.232 | 60.30278 |
| 2 | 135 | 2.9 | 8.903 | 21.088 | 12.762 | 11.52 | 3.041 | 60.304958 |
| 3 | 196 | 2.9 | 6.119 | 27.934 | 2 | 15.477 | 3 | 60.304145 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 150.1075 | 2.2 | 1.795041 / 28.69 | element 1 |
| 2 | 77.1608 | 9.5 | 1.49782 / 82.52 | element 2 |
| 3 | 756.3684 | 0.1 | air |  |
| 4 | 82.5453 | 8 | 1.49782 / 82.52 | element 3 |
| 5 | 581.7849 | 0 | air |  |
| 6 | 73.1642 | 8 | 1.49782 / 82.52 | element 4 |
| 7 | 427.5813 | d7 | air |  |
| 8 | 214.3299 | 2 | 1.834807 / 42.72 | element 5 |
| 9 | 33.7853 | 12.1976 | air |  |
| 10 | -109.238 | 2 | 1.49782 / 82.52 | element 6 |
| 11 | 39.0214 | 6 | 1.84666 / 23.78 | element 7 |
| 12 | 220.3271 | 4.295 | air |  |
| 13 | -55.0435 | 4 | 1.784723 / 25.68 | element 8 |
| 14 | -31.3217 | 2 | 1.834807 / 42.72 | element 9 |
| 15 | -1128.7256 | d15 | air |  |
| 16 | -4413.9629 | 4 | 1.72342 / 37.95 | element 10 |
| 17 | -90.7104 | 0.1 | air |  |
| 18 | 74.514 | 2 | 1.80809 / 22.79 | element 11 |
| 19 | 42.939 | 9 | 1.603001 / 65.46 | element 12 |
| 20 | -133.3513 | d20 | air |  |
| 21 | -90 | 2.5 | 1.84666 / 23.78 | element 13 |
| 22 | -222.6096 | d22 | air |  |
| 23 | infinity | 2 | air | stop |
| 24 | 181.5274 | 4 | 1.49782 / 82.52 | element 14 |
| 25 | -226.9093 | 0.1 | air |  |
| 26 | 42.1406 | 4 | 1.49782 / 82.52 | element 15 |
| 27 | 81.5898 | 17 | air |  |
| 28 | -5404.9164 | 4 | 1.72825 / 28.46 | element 16 |
| 29 | -46.9905 | 1.6 | 1.57957 / 53.71 | element 17 |
| 30 | 64.5686 | 3.5 | air |  |
| 31 | 1040.803 | 1.6 | 1.696797 / 55.52 | element 18 |
| 32 | 57.6196 | 5 | air |  |
| 33 | 329.9937 | 4.5 | 1.49782 / 82.52 | element 19 |
| 34 | -56.0769 | 1.1857 | air |  |
| 35 | 41.0985 | 6 | 1.49782 / 82.52 | element 20 |
| 36 | -1567.9225 | 4.0871 | air |  |
| 37 | -49.0618 | 2 | 1.84666 / 23.78 | element 21 |
| 38 | -109.7403 | d38 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.4 | mm | 0.286 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 60.30361 | mm | 0.241 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 135 | mm | 0.54 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 60.30361 | mm | 0.241 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 196 | mm | 0.784 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 60.30361 | mm | 0.241 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
