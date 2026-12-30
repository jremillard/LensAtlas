# Zoom projection lens, 7 elements, 80 to 120 mm, f/4.8 to 5.74

- lens: US5278698A/embodiment-14
- source: US5278698A
- example: Embodiment 14, in text.md
- type: zoom projection lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 80 to 120
- f_number: 4.8 to 5.74
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Magnifying projecting
lens". It has 7 elements with spherical surfaces only. The focal length is 80 to 120 mm at f/4.8 to
5.74. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: behind surface 6, at the distance s6 in the table, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | s6 | d14 |
|---|---|---|---|---|---|---|
| 1 | 80 | 4.8 | not given | 99.244 | 54.244 | 170.169942 |
| 2 | 100 | not given | not given | 66.849 | 21.849 | 191.858485 |
| 3 | 120 | 5.74 | not given | 45.137 | 0.137 | 213.639797 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -153.176 | 3 | 1.65844 / 50.9 | element 1 |
| 2 | 108.867 | 40.377 | air |  |
| 3 | -108.04 | 3 | 1.65844 / 50.9 | element 2 |
| 4 | 179.469 | 7 | air |  |
| 5 | 228.919 | 6.055 | 1.62004 / 36.3 | element 3 |
| 6 | -97.25 | d6 | air |  |
| 7 | 148.271 | 5.008 | 1.51633 / 64.1 | element 4 |
| 8 | -286.878 | 0 | air |  |
| 9 | 44.187 | 6.894 | 1.62004 / 36.3 | element 5 |
| 10 | 135.242 | 9.777 | air |  |
| 11 | 783.469 | 2.5 | 1.80518 / 25.4 | element 6 |
| 12 | 43.924 | 7 | air |  |
| 13 | 115.429 | 7.5 | 1.51633 / 64.1 | element 7 |
| 14 | -121.948 | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 80 | mm | 0.32 | printed | lens table of Embodiment 14 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 170.17 | mm | 0.681 | printed | lens table of Embodiment 14 in text.md |
| f_2 | focal length | position 2 | 100 | mm | 0.4 | printed | lens table of Embodiment 14 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 191.858 | mm | 0.767 | printed | lens table of Embodiment 14 in text.md |
| f_3 | focal length | position 3 | 120 | mm | 0.48 | printed | lens table of Embodiment 14 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 213.639 | mm | 0.855 | printed | lens table of Embodiment 14 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent prints d0 = 83.679, the distance from the aperture diaphragm to the last surface.
  s6 follows from it.
- Close objects: the patent also prints d6 for a screen at 4.25 m and 2.25 m.
