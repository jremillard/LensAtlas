# Camera lens, 7 elements, 5.35 mm, f/1.91

- lens: US9810885B2/example-2
- source: US9810885B2
- example: Example 2, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.35
- f_number: 1.91
- half_field_deg: 29.13
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH COMPANY, LTD. from the patent "Imaging-optical system, stereo camera
apparatus, and in-vehicle camera apparatus". It has 7 elements with spherical surfaces only. The
focal length is 5.35 mm at f/1.91, with a half field of 29.13 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.13 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.502 | 1.785 | 1.883 / 40.76 | element 1 |
| 2 | 42.806 | 0.1 | air |  |
| 3 | 3.535 | 0.861 | 1.72916 / 54.68 | element 2 |
| 4 | 2.038 | 1.336 | air |  |
| 5 | 9.253 | 2.169 | 1.71736 / 29.52 | element 3 |
| 6 | 13.281 | 0.1 | air |  |
| 7 | infinity | 0.385 | air | stop |
| 8 | -6.754 | 0.8 | 1.92286 / 18.9 | element 4 |
| 9 | 17.217 | 1.672 | 1.788 / 47.37 | element 5 |
| 10 | -3.833 | 0.227 | air |  |
| 11 | -19.867 | 1.25 | 1.816 / 46.62 | element 6 |
| 12 | -8.7 | 0.1 | air |  |
| 13 | 7.544 | 1.321 | 1.816 / 46.62 | element 7 |
| 14 | 17.279 | 2.724 | air |  |
| 15 | infinity | 1.541 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.1 | air |  |
| 17 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.130617 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.35 | mm | 0.0214 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
