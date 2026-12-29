# Zoom lens, 11 elements, 1 to 1.5 mm

- lens: US4159865A/embodiment-iv
- source: US4159865A
- example: Embodiment IV, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.5
- f_number: not given
- half_field_deg: 43 to 31.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system". It has 11 elements and one
aspheric surface. The focal length is 1 to 1.5 mm, with a half field of 43 to 31.3 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d22 |
|---|---|---|---|---|---|
| 1 | 1 | not given | 43 | 0.936 | 1.514279 |
| 2 | 1.1667 | not given | not given | 0.5502 | 1.641909 |
| 3 | 1.4999 | not given | 31.3 | 0.036 | 1.896876 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.5307 | 0.0958 | 1.62299 / 58.2 | element 1 |
| 2 | 1.2617 | 0.4694 | air | asphere |
| 3 | 9.2714 | 0.2306 | 1.64769 / 33.8 | element 2 |
| 4 | -5.5741 | 0.0004 | air |  |
| 5 | 8.9772 | 0.0898 | 1.60311 / 60.7 | element 3 |
| 6 | 0.8739 | 0.4139 | air |  |
| 7 | 0.868 | 0.0803 | 1.744 / 44.8 | element 4 |
| 8 | 1.019 | d8 | air |  |
| 9 | 2.3236 | 0.0762 | 1.60311 / 60.7 | element 5 |
| 10 | -432.0417 | 0.0125 | air |  |
| 11 | 1.4579 | 0.1196 | 1.60311 / 60.7 | element 6 |
| 12 | 9.1496 | 0.1455 | air |  |
| 13 | infinity | 0.1253 | air | stop |
| 14 | 3.1281 | 0.1419 | 1.60311 / 60.7 | element 7 |
| 15 | -2.0915 | 0.0724 | air |  |
| 16 | -0.8838 | 0.1321 | 1.62004 / 36.3 | element 8 |
| 17 | 1.5065 | 0.0777 | air |  |
| 18 | -3.3357 | 0.0417 | 1.80518 / 25.4 | element 9 |
| 19 | 6.3005 | 0.1441 | 1.713 / 53.9 | element 10 |
| 20 | -0.9613 | 0.0083 | air |  |
| 21 | -5.597 | 0.1364 | 1.8061 / 40.9 | element 11 |
| 22 | -1.7636 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 |
|---|---|---|
| 2 | 0 | -8.6396E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Embodiment IV in text.md |
| f_2 | focal length | position 2 | 1.1667 | mm | 0.006 | printed | lens table of Embodiment IV in text.md |
| f_3 | focal length | position 3 | 1.4999 | mm | 0.006 | printed | lens table of Embodiment IV in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
