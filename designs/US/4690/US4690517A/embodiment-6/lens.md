# Wide-angle lens, 12 elements, 100 mm, f/2.8

- lens: US4690517A/embodiment-6
- source: US4690517A
- example: Embodiment 6, in text.md
- type: wide-angle lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 47.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Nippon Kogaku K. K. from the patent "Retrofocus type wide angle lens". It has
12 elements with spherical surfaces only. The focal length is 100 mm at f/2.8, with a half field of
47.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 7.5985 behind surface 14, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 47.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 159.297 | 18.628 | 1.6172 / 54 | element 1 |
| 2 | 403.963 | 0.49 | air |  |
| 3 | 128.712 | 4.412 | 1.7847 / 26.1 | element 2 |
| 4 | 52.053 | 16.667 | air |  |
| 5 | 98.213 | 4.412 | 1.6968 / 55.6 | element 3 |
| 6 | 50.694 | 17.158 | air |  |
| 7 | 539.236 | 14.706 | 1.77279 / 49.4 | element 4 |
| 8 | 50.492 | 28.923 | 1.62588 / 35.6 | element 5 |
| 9 | -78.434 | 4.902 | 1.59319 / 67.9 | element 6 |
| 10 | -612.769 | 0.98 | air |  |
| 11 | 156.869 | 16.177 | 1.64831 / 33.8 | element 7 |
| 12 | -689.6 | 7.353 | air |  |
| 13 | -489.629 | 16.177 | 1.61266 / 44.4 | element 8 |
| 14 | -79.234 | 15.197 | air |  |
| 15 | -102.945 | 22.06 | 1.77279 / 49.4 | element 9 |
| 16 | -69.611 | 5.392 | 1.78472 / 25.8 | element 10 |
| 17 | 230.401 | 4.412 | air |  |
| 18 | -445.107 | 10.295 | 1.60311 / 60.7 | element 11 |
| 19 | -82.241 | 0.49 | air |  |
| 20 | 784.344 | 13.726 | 1.59319 / 67.9 | element 12 |
| 21 | -134.003 | 188.464184 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 6 in text.md |
| bf | paraxial focus from the last surface of the table |  | 188.5 | mm | 0.754 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that the stop lies directly in front of the seventh component, the cemented
  one, without a distance. Here it is put in the middle of that space.
