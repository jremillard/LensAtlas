# Camera lens, 11 elements, 100 mm, f/3.6

- lens: US6246833B1/example-8
- source: US6246833B1
- example: Example 8, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.6
- half_field_deg: 12.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Photographic lens and photographing
apparatus having the same". It has 11 elements with spherical surfaces only. The focal length is 100
mm at f/3.6, with a half field of 12.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 98.669 | 5.24 | 1.61772 / 49.8 | element 1 |
| 2 | -234.939 | 1.05 | air |  |
| 3 | 40.807 | 1.49 | 1.75084 / 27.7 | element 2 |
| 4 | 21.566 | 0.14 | air |  |
| 5 | 21.59 | 7.18 | 1.62041 / 60.3 | element 3 |
| 6 | 569.791 | 3.064 | air |  |
| 7 | -176.203 | 0.9 | 1.717 / 47.9 | element 4 |
| 8 | 31.118 | 1.27 | air |  |
| 9 | 63.089 | 0.9 | 1.62041 / 60.3 | element 5 |
| 10 | 20.099 | 3.15 | 1.7552 / 27.5 | element 6 |
| 11 | 47.015 | 25.414 | air |  |
| 12 | infinity | 11.833 | air | stop |
| 13 | -202.584 | 3.01 | 1.72 / 43.7 | element 7 |
| 14 | -49.73 | 0.15 | air |  |
| 15 | 94.159 | 4 | 1.744 / 44.8 | element 8 |
| 16 | -39.071 | 0.48 | air |  |
| 17 | -35.386 | 1.8 | 1.65446 / 33.6 | element 9 |
| 18 | 44.497 | 6.446 | air |  |
| 19 | -31.244 | 4.66 | 1.7552 / 27.5 | element 10 |
| 20 | -59.26 | 0.15 | air |  |
| 21 | 586.94 | 5.17 | 1.744 / 41.8 | element 11 |
| 22 | -44.721 | 74.036252 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 6, 11, 12, 18 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
