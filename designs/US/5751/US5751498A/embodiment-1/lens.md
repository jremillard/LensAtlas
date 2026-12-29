# Zoom lens, 8 elements, 39.1 to 102 mm, f/3.9 to 10.2

- lens: US5751498A/embodiment-1
- source: US5751498A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.1 to 102
- f_number: 3.9 to 10.2
- half_field_deg: 28.3 to 11.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 8
elements and one aspheric surface. The focal length is 39.1 to 102 mm at f/3.9 to 10.2, with a half
field of 28.3 to 11.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.8 behind surface 9, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d14 |
|---|---|---|---|---|---|
| 1 | 39.1 | 3.9 | 28.3 | 11.49 | 8.994862 |
| 2 | 70 | 7 | 17 | 5.32 | 34.593542 |
| 3 | 102 | 10.2 | 11.9 | 2.87 | 61.117995 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.992 | 2.1 | 1.51633 / 64.1 | element 1 |
| 2 | 30.803 | 1.88 | air |  |
| 3 | -13.957 | 1.74 | 1.804 / 46.6 | element 2 |
| 4 | -33.036 | 1.75 | air |  |
| 5 | 153.568 | 3.24 | 1.51742 / 52.4 | element 3 |
| 6 | -14.922 | 0.1 | air |  |
| 7 | 55.595 | 3.55 | 1.51821 / 65 | element 4 |
| 8 | -10.787 | 1.6 | 1.834 / 37.2 | element 5 |
| 9 | -22.425 | d9 | air |  |
| 10 | -40.015 | 2.67 | 1.58547 / 29.9 | element 6, asphere |
| 11 | -22.871 | 4.29 | air |  |
| 12 | -10.015 | 1.5 | 1.7725 / 49.6 | element 7 |
| 13 | -125.591 | 2 | 1.80518 / 25.4 | element 8 |
| 14 | -52.499 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | 6.9412E-05 | 2.9909E-07 | 4.2828E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.1 | mm | 0.156 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 34.6 | mm | 0.138 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 102 | mm | 0.408 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 61.1 | mm | 0.244 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
