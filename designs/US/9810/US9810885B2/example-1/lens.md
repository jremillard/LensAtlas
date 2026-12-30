# Camera lens, 7 elements, 5.35 mm, f/1.91

- lens: US9810885B2/example-1
- source: US9810885B2
- example: Example 1, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.35
- f_number: 1.91
- half_field_deg: 29.26
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH COMPANY, LTD. from the patent "Imaging-optical system, stereo camera
apparatus, and in-vehicle camera apparatus". It has 7 elements with spherical surfaces only. The
focal length is 5.35 mm at f/1.91, with a half field of 29.26 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.26 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.137 | 2 | 1.762 / 40.1 | element 1 |
| 2 | 32.8 | 0.1 | air |  |
| 3 | 5.9 | 1.57 | 1.72916 / 54.68 | element 2 |
| 4 | 2.133 | 1.18 | air |  |
| 5 | 10.35 | 2.4 | 1.72151 / 29.23 | element 3 |
| 6 | 25 | 0.1 | air |  |
| 7 | infinity | 0.35 | air | stop |
| 8 | -7.232 | 0.7 | 1.7552 / 27.51 | element 4 |
| 9 | 4.025 | 1.694 | 1.713 / 53.87 | element 5 |
| 10 | -4.7 | 0.28 | air |  |
| 11 | -12.552 | 1.15 | 1.7725 / 49.6 | element 6 |
| 12 | -5.517 | 0.1 | air |  |
| 13 | 21 | 1.22 | 1.6779 / 55.34 | element 7 |
| 14 | -18 | 4.27 | air |  |
| 15 | infinity | 1.541 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.1 | air |  |
| 17 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.19229 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.35 | mm | 0.0214 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
