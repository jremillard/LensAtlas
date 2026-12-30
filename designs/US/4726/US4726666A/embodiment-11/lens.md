# Zoom lens, 7 elements, 42.07 to 72 mm, f/3.6 to 4.6

- lens: US4726666A/embodiment-11
- source: US4726666A
- example: Embodiment 11, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 42.07 to 72
- f_number: 3.6 to 4.6
- half_field_deg: 28.5 to 16.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konishiroku Photo Industry Co., Ltd. from the patent "Two-group zoom lens". It has 7
elements and 2 aspheric surfaces. The focal length is 42.07 to 72 mm at f/3.6 to 4.6, with a half
field of 28.5 to 16.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d14 |
|---|---|---|---|---|---|
| 1 | 42.07 | 3.6 | 28.5 | 28.3 | 39.443464 |
| 2 | 55.18 | not given | not given | 12.7 | 46.561049 |
| 3 | 72 | 4.6 | 16.5 | 1 | 55.694719 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1291.128 | 1.6 | 1.717 / 47.9 | element 1 |
| 2 | 25.142 | 4.83 | air |  |
| 3 | 29.222 | 3.5 | 1.71736 / 29.5 | element 2 |
| 4 | 58.469 | d4 | air |  |
| 5 | 26.347 | 3 | 1.60311 / 60.7 | element 3 |
| 6 | -522.955 | 0.2 | air |  |
| 7 | 20.203 | 3 | 1.60311 / 60.7 | element 4 |
| 8 | 78.54 | 3 | air |  |
| 9 | 246.859 | 4.7 | 1.80518 / 25.4 | element 5 |
| 10 | 16.887 | 5.32 | air |  |
| 11 | -68.534 | 1.2 | 1.67003 / 47.3 | element 6 |
| 12 | -197.087 | 0.5 | air |  |
| 13 | 39.076 | 2.5 | 1.6727 / 32.1 | element 7, asphere |
| 14 | -316.71 | d14 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|---|---|
| 13 | -17.8548 | 1.75002E-05 | -1.76227E-06 | -3.25276E-07 | -2.97348E-08 | -1.51552E-09 | 4.18409E-11 | 1.67705E-11 | 1.01047E-13 | -8.21361E-13 |
| 14 | -4.87333 | 1.2534E-06 | -7.29761E-07 | -2.26702E-07 | -3.05027E-08 | -2.13313E-09 | 3.93265E-11 | 2.98463E-11 | 2.08242E-12 | -8.68686E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 42.07 | mm | 0.168 | printed | lens table of Embodiment 11 in text.md |
| f_2 | focal length | position 2 | 55.18 | mm | 0.221 | printed | lens table of Embodiment 11 in text.md |
| f_3 | focal length | position 3 | 72 | mm | 0.288 | printed | lens table of Embodiment 11 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.45 | mm | 0.158 | printed | lens table of Embodiment 11 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 46.57 | mm | 0.186 | printed | lens table of Embodiment 11 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 55.71 | mm | 0.223 | printed | lens table of Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent numbers the aspheric terms A1 to A9 and prints the powers beside them, 4 to 12.
