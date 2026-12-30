# Camera lens, 8 elements, 50.4 mm, f/2.55

- lens: US4807983A/example-5
- source: US4807983A
- example: Example 5, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 50.4
- f_number: 2.55
- half_field_deg: 23.25
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Photographic lens of extended focusing
range with improved stability of picture quality". It has 8 elements with spherical surfaces only.
The focal length is 50.4 mm at f/2.55, with a half field of 23.25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.25 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -325.25 | 2.2 | 1.72 / 50.2 | element 1 |
| 2 | -59.14 | 0.15 | air |  |
| 3 | 21.27 | 3.24 | 1.7725 / 49.6 | element 2 |
| 4 | 77.63 | 0.97 | air |  |
| 5 | -133.47 | 1.5 | 1.60562 / 43.7 | element 3 |
| 6 | 18.75 | 4.2 | air |  |
| 7 | infinity | 3.8 | air | stop |
| 8 | -16.41 | 1.67 | 1.7552 / 27.5 | element 4 |
| 9 | -59.43 | 3.65 | 1.7725 / 49.6 | element 5 |
| 10 | -19.4 | 0.15 | air |  |
| 11 | -258.63 | 2.4 | 1.7725 / 49.6 | element 6 |
| 12 | -40.59 | 0.8 | air |  |
| 13 | 150.63 | 1.9 | 1.65844 / 50.9 | element 7 |
| 14 | -899.48 | 0.8 | air |  |
| 15 | 62.71 | 1.75 | 1.62299 / 58.2 | element 8 |
| 16 | 43.02 | 40.362157 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50.4 | mm | 0.202 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 6, 12, 14 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
