# Camera lens, 15 elements, 1 mm, f/2

- lens: US4348085A/embodiment-1
- source: US4348085A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2
- half_field_deg: 47
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nippon Kogaku K.K. from the patent "Inverted telephoto type wide angle lens". It
has 15 elements with spherical surfaces only. The focal length is 1 mm at f/2, with a half field of
47 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.0905 behind surface 18, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 47 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.431 | 0.27 | 1.50137 / 56.5 | element 1 |
| 2 | 10.292 | 0.005 | air |  |
| 3 | 2.005 | 0.074 | 1.78797 / 47.5 | element 2 |
| 4 | 0.897 | 0.181 | air |  |
| 5 | 1.313 | 0.074 | 1.78797 / 47.5 | element 3 |
| 6 | 0.875 | 0.172 | air |  |
| 7 | 1.792 | 0.074 | 1.7481 / 52.2 | element 4 |
| 8 | 1.141 | 0.196 | air |  |
| 9 | -6.042 | 0.064 | 1.80411 / 46.6 | element 5 |
| 10 | 3.5 | 0.191 | 1.59507 / 35.6 | element 6 |
| 11 | -2.714 | 0.005 | air |  |
| 12 | 7.37 | 0.382 | 1.75692 / 31.7 | element 7 |
| 13 | -3.922 | 0.282 | 1.7481 / 52.2 | element 8 |
| 14 | -36.208 | 0.005 | air |  |
| 15 | 2.208 | 0.054 | 1.6968 / 55.6 | element 9 |
| 16 | 1.137 | 0.108 | air |  |
| 17 | 1.127 | 0.333 | 1.6228 / 56.9 | element 10 |
| 18 | -1.843 | 0.181 | air |  |
| 19 | -3.824 | 0.157 | 1.72342 / 47 | element 11 |
| 20 | -1.172 | 0.075 | air |  |
| 21 | -0.877 | 0.346 | 1.713 / 53.9 | element 12 |
| 22 | -0.809 | 0.228 | 1.79504 / 28.4 | element 13 |
| 23 | 2.76 | 0.076 | air |  |
| 24 | -8.761 | 0.186 | 1.79668 / 45.4 | element 14 |
| 25 | -1.186 | 0.005 | air |  |
| 26 | 3.257 | 0.221 | 1.50032 / 81.9 | element 15 |
| 27 | -2.499 | 1.843176 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 1.844 | mm | 0.00738 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is between the second and the third lens group. The middle of the
  space is taken.
