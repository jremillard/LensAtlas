# Zoom lens, 17 elements, 10.7 to 52 mm, f/2.47 to 3.6

- lens: US7139131B2/embodiment-5
- source: US7139131B2
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.7 to 52
- f_number: 2.47 to 3.6
- half_field_deg: 36.8 to 8.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
having the same". It has 17 elements and one aspheric surface. The focal length is 10.7 to 52 mm at
f/2.47 to 3.6, with a half field of 36.8 to 8.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d22 | d33 |
|---|---|---|---|---|---|---|---|---|
| 1 | 10.7 | 2.47 | 36.8 | 1.3 | 31.71 | 2.41 | 23.75 | 5.406197 |
| 2 | 24.64 | not given | not given | 26.39 | 13.2 | 13.01 | 13.15 | 8.53675 |
| 3 | 52 | 3.6 | 8.75 | 44.92 | 3.63 | 24 | 2.16 | 10.875347 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 86.597 | 2.2 | 2.0033 / 28.3 | element 1 |
| 2 | 60.933 | 8 | 1.48749 / 70.2 | element 2 |
| 3 | 575.874 | 0.2 | air |  |
| 4 | 57.564 | 5 | 1.696797 / 55.5 | element 3 |
| 5 | 152.745 | d5 | air |  |
| 6 | 69.553 | 1.5 | 1.743997 / 44.8 | element 4 |
| 7 | 12.681 | 7.7 | air |  |
| 8 | -87.086 | 1.2 | 1.712995 / 53.9 | element 5 |
| 9 | 31.485 | 0.2 | air |  |
| 10 | 19.959 | 4.8 | 1.805181 / 25.4 | element 6 |
| 11 | 205.19 | 0.7 | air |  |
| 12 | -189.317 | 1.05 | 1.60342 / 38 | element 7 |
| 13 | 46.681 | d13 | air |  |
| 14 | infinity | 1.4 | air | stop |
| 15 | -25.412 | 0.7 | 1.800999 / 35 | element 8 |
| 16 | 21.168 | 3.8 | 1.693501 / 53.2 | element 9 |
| 17 | -21.644 | 0.12 | air |  |
| 18 | 40.587 | 3.2 | 1.719995 / 50.2 | element 10 |
| 19 | -49.292 | d19 | air |  |
| 20 | -31.01 | 2.05 | 1.84666 / 23.9 | element 11 |
| 21 | -16.841 | 0.75 | 1.638539 / 55.4 | element 12 |
| 22 | -4955.327 | d22 | air |  |
| 23 | -200.777 | 3 | 1.583126 / 59.4 | element 13, asphere |
| 24 | -43.989 | 1.4 | air |  |
| 25 | -29.407 | 1.1 | 1.84666 / 23.9 | element 14 |
| 26 | -880.863 | 5.4 | 1.51633 / 64.1 | element 15 |
| 27 | -25.603 | 0.2 | air |  |
| 28 | 92.993 | 5.6 | 1.43875 / 95 | element 16 |
| 29 | -36.192 | 0.2 | air |  |
| 30 | 98.165 | 3.8 | 1.43875 / 95 | element 17 |
| 31 | -88.335 | 2 | air |  |
| 32 | infinity | 30 | 1.51633 / 64.1 |  |
| 33 | infinity | d33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 23 | 165.286 | -1.15849E-05 | 7.1162E-09 | -6.4158E-11 | 3.01107E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.7 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 24.64 | mm | 0.0986 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 52 | mm | 0.208 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
