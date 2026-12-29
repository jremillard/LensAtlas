# Zoom lens, 6 elements, 29.44 to 110 mm, f/3.7 to 14

- lens: US6545820B2/embodiment-1
- source: US6545820B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.44 to 110
- f_number: 3.7 to 14
- half_field_deg: 35.8 to 11.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Pentax Corporation from the patent "Zoom lens system". It has 6 elements and 2
aspheric surfaces. The focal length is 29.44 to 110 mm at f/3.7 to 14, with a half field of 35.8 to
11.1 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d11 |
|---|---|---|---|---|---|
| 1 | 29.44 | 3.7 | 35.8 | 11.07 | 7.953249 |
| 2 | 77 | 9.8 | 15.7 | 3.65 | 49.806342 |
| 3 | 110 | 14 | 11.1 | 2.28 | 78.690261 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -16.294 | 2.53 | 1.83481 / 42.7 | element 1 |
| 2 | -56.654 | 0.25 | air |  |
| 3 | 18.014 | 4.91 | 1.48749 / 70.2 | element 2 |
| 4 | -9.275 | 1.38 | 1.834 / 37.2 | element 3 |
| 5 | -50.347 | 0.44 | air |  |
| 6 | 41.926 | 3.1 | 1.73077 / 40.5 | element 4 |
| 7 | -14.577 | d7 | air | asphere |
| 8 | -85.796 | 2.46 | 1.58547 / 29.9 | element 5, asphere |
| 9 | -30.955 | 4.42 | air |  |
| 10 | -9.4 | 1.5 | 1.83481 / 42.7 | element 6 |
| 11 | -53.508 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | 0 | 8.633E-05 | -4.202E-08 | 1.646E-09 |
| 8 | 0 | 8.318E-05 | 1.995E-07 | 7.078E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.44 | mm | 0.118 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.94 | mm | 0.0318 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 77 | mm | 0.308 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 49.67 | mm | 0.199 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 110 | mm | 0.44 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 78.62 | mm | 0.314 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
