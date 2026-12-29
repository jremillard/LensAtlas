# Zoom lens, 16 elements, 28.8 to 97 mm, f/4

- lens: US4527867A/embodiment-4
- source: US4527867A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 97
- f_number: 4
- half_field_deg: 38.28 to 12.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Wide angle zoom lens". It has 16 elements with
spherical surfaces only. The focal length is 28.8 to 97 mm at f/4, with a half field of 38.28 to
12.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 15. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d14 | d19 | d24 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 4 | 38.28 | 38.047 | 3.276 | 13.647 | 0.831 | 41.868946 |
| 2 | 52.855 | 4 | not given | 13.969 | 12.623 | 8.514 | 5.963 | 41.869813 |
| 3 | 97 | 4 | 12.05 | 0.913 | 27.011 | 1.779 | 12.699 | 41.871555 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 167.347 | 4.5 | 1.65844 / 50.85 | element 1 |
| 2 | -519.92 | 0.1 | air |  |
| 3 | 131.827 | 2 | 1.713 / 53.94 | element 2 |
| 4 | 38 | 7.33 | air |  |
| 5 | -153.44 | 1.5 | 1.755 / 52.33 | element 3 |
| 6 | 37.832 | 3.9 | 1.84666 / 23.83 | element 4 |
| 7 | 75.998 | d7 | air |  |
| 8 | 87.981 | 4.88 | 1.6968 / 55.46 | element 5 |
| 9 | -34.19 | 1.1 | 1.84666 / 23.83 | element 6 |
| 10 | -112.137 | 0.1 | air |  |
| 11 | 165.71 | 3.04 | 1.5168 / 64.2 | element 7 |
| 12 | -67.114 | 0.1 | air |  |
| 13 | 27.957 | 4 | 1.5168 / 64.2 | element 8 |
| 14 | 76.952 | d14 | air |  |
| 15 | 67.435 | 1 | 1.5168 / 64.2 | element 9 |
| 16 | 36.999 | 1.9 | air |  |
| 17 | -32.339 | 1 | 1.6968 / 55.46 | element 10 |
| 18 | 17.706 | 2.2 | 1.80518 / 25.46 | element 11 |
| 19 | 46.091 | d19 | air |  |
| 20 | -639.11 | 3.92 | 1.744 / 44.87 | element 12 |
| 21 | -28.382 | 0.1 | air |  |
| 22 | 68.486 | 7.5 | 1.58913 / 61.25 | element 13 |
| 23 | -21.141 | 1.1 | 1.80518 / 25.46 | element 14 |
| 24 | -5298.5 | d24 | air |  |
| 25 | 237.362 | 1.2 | 1.713 / 53.94 | element 15 |
| 26 | 54.862 | 3.4 | 1.68893 / 31.16 | element 16 |
| 27 | -352.816 | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 52.855 | mm | 0.211 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 97 | mm | 0.5 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text speaks of a diaphragm in front of the third lens group, without a distance.
