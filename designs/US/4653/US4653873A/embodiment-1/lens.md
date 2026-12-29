# Zoom lens, 15 elements, 25.7 to 73 mm, f/4

- lens: US4653873A/embodiment-1
- source: US4653873A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 25.7 to 73
- f_number: 4
- half_field_deg: 41.6 to 16
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens". It has 15 elements with spherical
surfaces only. The focal length is 25.7 to 73 mm at f/4, with a half field of 41.6 to 16 degrees.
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
| 1 | 25.7 | 4 | 41.6 | 31.908 | 4.542 | 8.969 | 40.673482 |
| 2 | 43.314 | 4 | not given | 12.109 | 10.517 | 5.856 | 47.004779 |
| 3 | 73 | 4 | 16 | 1.221 | 19.425 | 1.528 | 56.130486 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 94.156 | 1.6 | 1.67003 / 47.2 | element 1 |
| 2 | 33.236 | 7.8 | air |  |
| 3 | 220.768 | 4.4 | 1.755 / 52.33 | element 2 |
| 4 | -128.656 | 0.1 | air |  |
| 5 | 99.691 | 1.4 | 1.6968 / 55.46 | element 3 |
| 6 | 45.897 | 4.7 | air |  |
| 7 | -110.865 | 1.3 | 1.755 / 52.33 | element 4 |
| 8 | 25.117 | 5.5 | 1.84666 / 23.83 | element 5 |
| 9 | 78.553 | d9 | air |  |
| 10 | 99.482 | 2.3 | 1.713 / 53.94 | element 6 |
| 11 | -161.832 | 0.1 | air |  |
| 12 | 76.169 | 0.9 | 1.84666 / 23.83 | element 7 |
| 13 | 20.565 | 5 | 1.755 / 52.33 | element 8 |
| 14 | 445.917 | 0.1 | air |  |
| 15 | 29.76 | 3.7 | 1.62041 / 60.34 | element 9 |
| 16 | -364.194 | d16 | air |  |
| 17 | -83.25 | 1.8 | 1.84666 / 23.83 | element 10 |
| 18 | -25.292 | 0.9 | 1.713 / 53.94 | element 11 |
| 19 | 57.893 | 2.3 | air |  |
| 20 | -32.375 | 0.9 | 1.6968 / 55.46 | element 12 |
| 21 | 435.585 | d21 | air |  |
| 22 | -235.012 | 3.1 | 1.6968 / 55.46 | element 13 |
| 23 | -24.932 | 0.1 | air |  |
| 24 | 121.076 | 7.5 | 1.58913 / 61.25 | element 14 |
| 25 | -15.903 | 1 | 1.834 / 37.34 | element 15 |
| 26 | -58.017 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.7 | mm | 0.103 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 43.314 | mm | 0.173 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 73 | mm | 0.5 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is between the second and the third lens group. The space is variable
  and no distance is printed.
