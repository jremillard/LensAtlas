# Zoom lens, 16 elements, 1 to 21.061 mm, f/1.65 to 2.88

- lens: US7245442B2/embodiment-3
- source: US7245442B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 21.061
- f_number: 1.65 to 2.88
- half_field_deg: 30.16 to 1.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image pickup". It has 16 elements
and 2 aspheric surfaces. The focal length is 1 to 21.061 mm at f/1.65 to 2.88, with a half field of
30.16 to 1.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d14 | d23 | d28 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.65 | 30.155 | 0.188 | 9.932 | 1.779 | 0.535 | 0.581684 |
| 2 | 9.196 | 2.18 | 3.57 | 7.97 | 2.15 | 0.733 | 1.581 | 0.581237 |
| 3 | 21.061 | 2.88 | 1.495 | 9.308 | 0.812 | 2.054 | 0.26 | 0.582216 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.3809 | 0.502 | 1.84666 / 23.8 | element 1 |
| 2 | 13.954 | 1.532 | 1.456 / 90.3 | element 2 |
| 3 | -214.7871 | 0.05 | air |  |
| 4 | 13.1105 | 0.831 | 1.603 / 65.5 | element 3 |
| 5 | 46.9098 | 0.05 | air |  |
| 6 | 9.406 | 0.871 | 1.497 / 81.6 | element 4 |
| 7 | 23.8113 | d7 | air |  |
| 8 | 15.8186 | 0.176 | 1.83481 / 43 | element 5 |
| 9 | 1.9593 | 1.095 | air |  |
| 10 | -8.0108 | 0.151 | 1.883 / 40.8 | element 6 |
| 11 | 25.7611 | 0.05 | air |  |
| 12 | 3.4385 | 0.814 | 1.80809 / 22.8 | element 7 |
| 13 | -8.9759 | 0.151 | 1.883 / 40.8 | element 8 |
| 14 | 6.3992 | d14 | air |  |
| 15 | infinity | 0.628 | air | stop |
| 16 | -5.9219 | 0.151 | 1.7495 / 35.3 | element 9 |
| 17 | 4.7066 | 0.548 | 1.84666 / 23.8 | element 10 |
| 18 | -19.4034 | 0.151 | air |  |
| 19 | 15.6193 | 1.228 | 1.58913 / 61.3 | element 11, asphere |
| 20 | -2.1337 | 0.213 | 1.883 / 40.8 | element 12 |
| 21 | -7.7932 | 0.085 | air |  |
| 22 | -21.9672 | 1.221 | 1.497 / 81.6 | element 13 |
| 23 | -3.0471 | d23 | air |  |
| 24 | 5.2667 | 1.253 | 1.58913 / 61.3 | element 14, asphere |
| 25 | 179.9768 | 0.126 | air |  |
| 26 | 5.4066 | 0.151 | 1.84666 / 23.8 | element 15 |
| 27 | 3.0843 | 1.03 | 1.48749 / 70.4 | element 16 |
| 28 | 12.1193 | d28 | air |  |
| 29 | infinity | 3.905 | 1.5168 / 64.2 |  |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 19 | -0.535226 | -3.67375E-03 | -3.40086E-04 | 1.00074E-05 | -2.34761E-05 |
| 24 | -0.317306 | -5.39214E-04 | -3.00931E-05 | 5.32791E-06 | 1.18175E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.583 | mm | 0.006 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 9.196 | mm | 0.0368 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.583 | mm | 0.006 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 21.061 | mm | 0.0842 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.583 | mm | 0.0105 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
