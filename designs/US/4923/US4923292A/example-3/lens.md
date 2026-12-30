# Camera lens, 8 elements, 49.98 mm, f/2.8

- lens: US4923292A/example-3
- source: US4923292A
- example: Example 3, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 49.98
- f_number: 2.8
- half_field_deg: 23.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Macro lens system". It has 8
elements with spherical surfaces only. The focal length is 49.98 mm at f/2.8, with a half field of
23.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 5.945 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.29 | 1.5 | 1.61405 / 55 | element 1 |
| 2 | 26.77 | 11.59 | air |  |
| 3 | 26.134 | 6.01 | 1.60311 / 60.7 | element 2 |
| 4 | 1322.823 | 6.82 | air |  |
| 5 | 16.253 | 3.8 | 1.80518 / 25.4 | element 3 |
| 6 | 12.801 | 11.89 | air |  |
| 7 | -12.939 | 1.2 | 1.69895 / 30.1 | element 4 |
| 8 | 114.481 | 4.7 | 1.6968 / 55.5 | element 5 |
| 9 | -17.651 | 0.05 | air |  |
| 10 | 77.782 | 2.97 | 1.8061 / 40.9 | element 6 |
| 11 | -51.908 | 0.75 | air |  |
| 12 | 406.012 | 1.3 | 1.6935 / 53.2 | element 7 |
| 13 | 38.351 | 2.72 | air |  |
| 14 | 152.956 | 2.84 | 1.60323 / 42.3 | element 8 |
| 15 | -73.724 | 40.042976 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 49.98 | mm | 0.2 | printed | lens table of Example 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 40.04 | mm | 0.16 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
