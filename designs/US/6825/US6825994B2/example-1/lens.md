# Telephoto lens, 14 elements, 180 mm, f/3.6

- lens: US6825994B2/example-1
- source: US6825994B2
- example: Example 1, in text.md
- type: telephoto lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 180
- f_number: 3.6
- half_field_deg: 8.65
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Photographic optical system". It has 14
elements with spherical surfaces only. The focal length is 180 mm at f/3.6, with a half field of
8.65 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 8.65 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 304.816 | 4.29 | 1.48749 / 70.2 | element 1 |
| 2 | -185.124 | 0.2 | air |  |
| 3 | 126.044 | 7.44 | 1.497 / 81.5 | element 2 |
| 4 | -89.603 | 2.15 | air |  |
| 5 | -80.808 | 2.7 | 1.801 / 35 | element 3 |
| 6 | -506.338 | 0.2 | air |  |
| 7 | 80.402 | 4.63 | 1.497 / 81.5 | element 4 |
| 8 | 359.596 | 5.83 | air |  |
| 9 | 51.039 | 2.9 | 1.80518 / 25.4 | element 5 |
| 10 | 40.198 | 1.36 | air |  |
| 11 | 52.901 | 6.13 | 1.48749 / 70.2 | element 6 |
| 12 | -180.408 | 2.69 | air |  |
| 13 | -242.79 | 1.8 | 1.883 / 40.8 | element 7 |
| 14 | 38.024 | 5.57 | air |  |
| 15 | -64.352 | 1.6 | 1.48749 / 70.2 | element 8 |
| 16 | 42.112 | 5.08 | 1.84666 / 23.9 | element 9 |
| 17 | -1388.605 | 19.4 | air |  |
| 18 | infinity | 18.77 | air | stop |
| 19 | 35.581 | 6.5 | 1.762 / 40.1 | element 10 |
| 20 | infinity | 0.15 | air |  |
| 21 | 87.733 | 6.5 | 1.497 / 81.5 | element 11 |
| 22 | -47.307 | 2 | 1.5927 / 35.3 | element 12 |
| 23 | 23.569 | 28.9 | air |  |
| 24 | infinity | 11.36 | air |  |
| 25 | -30.318 | 3 | 1.834 / 37.2 | element 13 |
| 26 | -42.248 | 0.15 | air |  |
| 27 | 112.95 | 6.5 | 1.48749 / 70.2 | element 14 |
| 28 | -62.27 | 67.722316 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 180 | mm | 0.72 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 12, 17, 18, 23 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
