# Zoom lens, 15 elements, 24.8 to 72.8 mm, f/4

- lens: US4653873A/embodiment-3
- source: US4653873A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.8 to 72.8
- f_number: 4
- half_field_deg: 42.7 to 16.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens". It has 15 elements with spherical
surfaces only. The focal length is 24.8 to 72.8 mm at f/4, with a half field of 42.7 to 16.1
degrees. The table gives 3 positions.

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
| 1 | 24.8 | 4 | 42.7 | 31.949 | 3.708 | 9.259 | 41.583794 |
| 2 | 42.49 | 4 | not given | 12.018 | 9.876 | 5.946 | 49.006085 |
| 3 | 72.8 | 4 | 16.1 | 1.433 | 19.311 | 1.457 | 59.788575 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 95.222 | 1.6 | 1.66672 / 48.3 | element 1 |
| 2 | 35.025 | 7.6 | air |  |
| 3 | 188.753 | 4.5 | 1.6968 / 55.46 | element 2 |
| 4 | -147.207 | 0.1 | air |  |
| 5 | 105.648 | 1.4 | 1.62041 / 60.34 | element 3 |
| 6 | 40.548 | 5.1 | air |  |
| 7 | -191.182 | 1.3 | 1.755 / 52.33 | element 4 |
| 8 | 24.566 | 5.5 | 1.84666 / 23.83 | element 5 |
| 9 | 66.528 | d9 | air |  |
| 10 | 86.785 | 2.3 | 1.713 / 53.94 | element 6 |
| 11 | -311.359 | 0.1 | air |  |
| 12 | 78.584 | 0.9 | 1.84666 / 23.83 | element 7 |
| 13 | 21.564 | 5 | 1.755 / 52.33 | element 8 |
| 14 | 541.895 | 0.1 | air |  |
| 15 | 29.638 | 3.7 | 1.62041 / 60.34 | element 9 |
| 16 | -436.795 | d16 | air |  |
| 17 | -103.359 | 1.9 | 1.84666 / 23.83 | element 10 |
| 18 | -28.864 | 0.9 | 1.713 / 53.94 | element 11 |
| 19 | 62.037 | 2.3 | air |  |
| 20 | -31.025 | 0.9 | 1.713 / 53.94 | element 12 |
| 21 | 1800.352 | d21 | air |  |
| 22 | -157.739 | 3 | 1.713 / 53.94 | element 13 |
| 23 | -24.981 | 0.1 | air |  |
| 24 | 104.923 | 7.2 | 1.58913 / 61.25 | element 14 |
| 25 | -16.23 | 1.1 | 1.834 / 37.34 | element 15 |
| 26 | -57.58 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.8 | mm | 0.0992 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 42.49 | mm | 0.17 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 72.8 | mm | 0.291 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is between the second and the third lens group. The space is variable
  and no distance is printed.
