# Zoom lens, 11 elements, 100 to 190.97 mm, f/3.5

- lens: US4169660A/embodiment-14
- source: US4169660A
- example: Embodiment 14, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 190.97
- f_number: 3.5
- half_field_deg: 31
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nippon Kogaku K.K. from the patent "Wide-angle zoom lens system". It has 11 elements
with spherical surfaces only. The focal length is 100 to 190.97 mm at f/3.5. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d20 |
|---|---|---|---|---|---|
| 1 | 100 | 3.5 | 31 | 96.316 | 121.00095 |
| 2 | 137.4 | 3.5 | not given | 44.285 | 146.808433 |
| 3 | 190.97 | 3.5 | not given | 5.264 | 183.763186 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 122.527 | 22.76 | 1.60311 / 60.7 | element 1 |
| 2 | 834.331 | 1.94 | air |  |
| 3 | 428.8 | 4.16 | 1.6968 / 55.6 | element 2 |
| 4 | 63.108 | 18.36 | air |  |
| 5 | 513.233 | 4.16 | 1.713142 / 53.9 | element 3 |
| 6 | 93.41 | 18.72 | air |  |
| 7 | 92.28 | 10.83 | 1.69895 / 30 | element 4 |
| 8 | 184.992 | d8 | air |  |
| 9 | 104.729 | 19.71 | 1.62041 / 60.3 | element 5 |
| 10 | -124.514 | 3.7 | 1.62004 / 36.3 | element 6 |
| 11 | -503.795 | 6.94 | air |  |
| 12 | 57.902 | 14.1 | 1.5168 / 64.2 | element 7 |
| 13 | 249.004 | 7.42 | air |  |
| 14 | -241.908 | 9.37 | 1.80518 / 25.5 | element 8 |
| 15 | -184.314 | 2.78 | 1.72825 / 28.3 | element 9 |
| 16 | 56.464 | 8.78 | air |  |
| 17 | -199.298 | 8.66 | 1.62588 / 35.6 | element 10 |
| 18 | -78.755 | 0.28 | air |  |
| 19 | 103.43 | 7.96 | 1.62588 / 35.6 | element 11 |
| 20 | 295.655 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Embodiment 14 in text.md |
| f_2 | focal length | position 2 | 137.4 | mm | 0.55 | printed | lens table of Embodiment 14 in text.md |
| f_3 | focal length | position 3 | 190.97 | mm | 0.764 | printed | lens table of Embodiment 14 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 121.01 | mm | 0.484 | printed | lens table of Embodiment 14 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 146.83 | mm | 0.587 | printed | lens table of Embodiment 14 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 183.81 | mm | 0.735 | printed | lens table of Embodiment 14 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the text gives 31 degrees for the shortest focal length, for Embodiments 1 to 6, 13 and 14
  together.
- Field: the text gives 31 degrees for the shortest focal length, for Embodiments 1 to 6, 13 and 14
  together.
