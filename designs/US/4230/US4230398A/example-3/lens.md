# Zoom lens, 16 elements, 1 mm, f/1.4

- lens: US4230398A/example-3
- source: US4230398A
- example: Example 3, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.4
- half_field_deg: 25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system". It has 16 elements with
spherical surfaces only. The focal length is 1 mm at f/1.4, with a half field of 25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.302 behind surface 8, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.306 | 0.364 | 1.80518 / 25.4 | element 1 |
| 2 | 6.179 | 0.409 | air |  |
| 3 | 6.639 | 1.43 | 1.60311 / 60.7 | element 2 |
| 4 | -15.984 | 0.013 | air |  |
| 5 | 5.119 | 0.68 | 1.60311 / 60.7 | element 3 |
| 6 | 10.986 | 0.246 | air |  |
| 7 | 6.339 | 0.13 | 1.744 / 44.8 | element 4 |
| 8 | 1.766 | 0.604 | air |  |
| 9 | -2.332 | 0.13 | 1.65844 / 50.9 | element 5 |
| 10 | 2.332 | 0.429 | 1.80518 / 25.4 | element 6 |
| 11 | -206.861 | 4.77 | air |  |
| 12 | -2.838 | 0.117 | 1.6935 / 43.3 | element 7 |
| 13 | 10.546 | 0.195 | 1.80518 / 25.4 | element 8 |
| 14 | -79.901 | 0.33 | air |  |
| 15 | -19.296 | 0.26 | 1.60311 / 60.7 | element 9 |
| 16 | -4.609 | 0.013 | air |  |
| 17 | 6.787 | 0.364 | 1.60311 / 60.7 | element 10 |
| 18 | -6.787 | 0.13 | air |  |
| 19 | infinity | 1.43 | 1.51633 / 64.1 |  |
| 20 | infinity | 0.806 | air |  |
| 21 | 3.599 | 0.399 | 1.60311 / 60.7 | element 11 |
| 22 | 349.688 | 0.024 | air |  |
| 23 | 4.403 | 0.411 | 1.60311 / 60.7 | element 12 |
| 24 | -17.035 | 0.11 | air |  |
| 25 | -4.185 | 0.13 | 1.80518 / 25.4 | element 13 |
| 26 | 7.739 | 1.434 | air |  |
| 27 | 9.492 | 0.444 | 1.6485 / 53 | element 14 |
| 28 | -2.812 | 0.019 | air |  |
| 29 | 3.441 | 0.38 | 1.63636 / 35.4 | element 15 |
| 30 | -5.82 | 0.052 | air |  |
| 31 | -3.074 | 0.13 | 1.80518 / 25.4 | element 16 |
| 32 | 11.022 | 0.087 | air |  |
| 33 | infinity | 0.884 | 1.63854 / 55.4 |  |
| 34 | infinity | 1.215208 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The space after surface 6, 11, 14 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
