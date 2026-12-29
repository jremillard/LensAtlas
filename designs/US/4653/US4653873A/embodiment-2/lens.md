# Zoom lens, 15 elements, 24.8 to 70 mm, f/4

- lens: US4653873A/embodiment-2
- source: US4653873A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.8 to 70
- f_number: 4
- half_field_deg: 42.7 to 16.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens". It has 15 elements with spherical
surfaces only. The focal length is 24.8 to 70 mm at f/4, with a half field of 42.7 to 16.6 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 17. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d16 | d21 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 24.8 | 4 | 42.7 | 30.884 | 4.002 | 9.33 | 40.672617 |
| 2 | 41.665 | 4 | not given | 11.715 | 10.287 | 6.092 | 46.603459 |
| 3 | 70 | 4 | 16.6 | 1.208 | 19.613 | 1.525 | 55.169168 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 90.049 | 1.6 | 1.66672 / 48.3 | element 1 |
| 2 | 33.9 | 7.6 | air |  |
| 3 | 218.528 | 4.5 | 1.713 / 53.94 | element 2 |
| 4 | -144.319 | 0.1 | air |  |
| 5 | 102.913 | 1.4 | 1.64 / 60.15 | element 3 |
| 6 | 41.332 | 5 | air |  |
| 7 | -149.196 | 1.3 | 1.755 / 52.33 | element 4 |
| 8 | 25.242 | 5.5 | 1.84666 / 23.83 | element 5 |
| 9 | 73.93 | d9 | air |  |
| 10 | 99.221 | 2.3 | 1.713 / 53.94 | element 6 |
| 11 | -176.043 | 0.1 | air |  |
| 12 | 98.353 | 0.9 | 1.84666 / 23.83 | element 7 |
| 13 | 22.34 | 5 | 1.755 / 52.33 | element 8 |
| 14 | -2907.673 | 0.1 | air |  |
| 15 | 29.376 | 3.7 | 1.62041 / 60.34 | element 9 |
| 16 | -380.375 | d16 | air |  |
| 17 | -76.959 | 1.9 | 1.84666 / 23.83 | element 10 |
| 18 | -26.088 | 0.9 | 1.713 / 53.94 | element 11 |
| 19 | 86.694 | 2.3 | air |  |
| 20 | -34.298 | 0.9 | 1.6968 / 55.46 | element 12 |
| 21 | 144.605 | d21 | air |  |
| 22 | -228.816 | 3 | 1.6968 / 55.46 | element 13 |
| 23 | -24.46 | 0.1 | air |  |
| 24 | 126.483 | 7.2 | 1.58913 / 61.25 | element 14 |
| 25 | -15.949 | 1.1 | 1.834 / 37.34 | element 15 |
| 26 | -57.092 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.8 | mm | 0.0992 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 41.665 | mm | 0.167 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 70 | mm | 0.5 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is between the second and the third lens group. The space is variable
  and no distance is printed.
