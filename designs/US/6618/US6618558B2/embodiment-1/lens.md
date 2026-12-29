# Zoom lens, 5 elements, 39 to 120 mm, f/5.6 to 13.2

- lens: US6618558B2/embodiment-1
- source: US6618558B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 120
- f_number: 5.6 to 13.2
- half_field_deg: 28.2 to 10.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Pentax Corporation from the patent "Zoom lens system". It has 5 elements and 2
aspheric surfaces. The focal length is 39 to 120 mm at f/5.6 to 13.2, with a half field of 28.2 to
10.2 degrees. The table gives 3 positions.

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
| 1 | 39 | 5.6 | 28.2 | 15.7 | 10.441306 |
| 2 | 70 | 9.8 | 17 | 7.93 | 38.434737 |
| 3 | 120 | 13.2 | 10.2 | 3.85 | 83.737047 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -18.684 | 1.4 | 1.80518 / 25.4 | element 1 |
| 2 | -30.782 | 0.5 | air |  |
| 3 | 22.158 | 1.8 | 1.58547 / 29.9 | element 2, asphere |
| 4 | 23.291 | 3.19 | air |  |
| 5 | 37.346 | 3.8 | 1.48749 / 70.2 | element 3 |
| 6 | -14.291 | d6 | air |  |
| 7 | -50.155 | 3.03 | 1.58547 / 29.9 | element 4, asphere |
| 8 | -19.499 | 3.74 | air |  |
| 9 | -10.122 | 1.4 | 1.83481 / 42.7 | element 5 |
| 10 | -43.362 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -8.1129E-05 | -5.7276E-07 | 0 |
| 7 | 0 | 5.9482E-05 | 5.8776E-07 | 1.1987E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 10.43 | mm | 0.0417 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 38.4 | mm | 0.154 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 120 | mm | 0.48 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 83.53 | mm | 0.334 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
