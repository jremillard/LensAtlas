# Zoom lens, 5 elements, 39 to 68 mm, f/5 to 8.7

- lens: US5663838A/embodiment-5
- source: US5663838A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 68
- f_number: 5 to 8.7
- half_field_deg: 28.5 to 17.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 5
elements and 2 aspheric surfaces. The focal length is 39 to 68 mm at f/5 to 8.7, with a half field
of 28.5 to 17.6 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d10 |
|---|---|---|---|---|---|
| 1 | 39 | 5 | 28.5 | 13.14 | 13.860227 |
| 2 | 50 | 6.4 | 23.2 | 9.12 | 25.180316 |
| 3 | 68 | 8.7 | 17.6 | 5.35 | 43.688914 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -23.601 | 1.4 | 1.7552 / 27.5 | element 1 |
| 2 | -40.492 | 0.5 | air |  |
| 3 | 97.196 | 1.6 | 1.58547 / 29.9 | element 2 |
| 4 | 51.567 | 3.32 | air | asphere |
| 5 | 41.024 | 6 | 1.48749 / 70.2 | element 3 |
| 6 | -12.606 | d6 | air |  |
| 7 | -102.979 | 3.23 | 1.58547 / 29.9 | element 4, asphere |
| 8 | -22.558 | 3.63 | air |  |
| 9 | -11.05 | 1.4 | 1.72342 / 38 | element 5 |
| 10 | -183.134 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | 1.3073E-04 | 7.9584E-07 | 5.8632E-09 |
| 7 | 0 | 4.69E-05 | 1.2022E-07 | 2.4993E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.86 | mm | 0.0554 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 25.17 | mm | 0.101 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | lens table of Embodiment 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 43.69 | mm | 0.175 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
