# Zoom lens, 22 elements, 8.75 to 127 mm, f/1.72 to 2.21

- lens: US5579172A/embodiment-8
- source: US5579172A
- example: Embodiment 8, in text.md
- type: zoom lens
- elements: 22
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.75 to 127
- f_number: 1.72 to 2.21
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 22 elements and one
aspheric surface. The focal length is 8.75 to 127 mm at f/1.72 to 2.21. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d18 | d21 |
|---|---|---|---|---|---|---|
| 1 | 8.75 | 1.72 | not given | 0.6738 | 38.5731 | 7.9358 |
| 2 | 40 | not given | not given | 30.2143 | 4.9655 | 12.0029 |
| 3 | 127 | 2.21 | not given | 39.6408 | 3.1477 | 4.3941 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 275.43 | 1.7 | 1.80518 / 25.4 | element 1 |
| 2 | 76.558 | 3.98 | air |  |
| 3 | 107.226 | 10.15 | 1.43875 / 95 | element 2 |
| 4 | -218.065 | 7.73 | air |  |
| 5 | 70.934 | 9.65 | 1.59319 / 67.9 | element 3 |
| 6 | -1255.712 | 0.1 | air |  |
| 7 | 48.838 | 7.35 | 1.59319 / 67.9 | element 4 |
| 8 | 149.387 | d8 | air |  |
| 9 | 194.056 | 0.9 | 1.90265 / 35.8 | element 5 |
| 10 | 12.514 | 5.2 | air |  |
| 11 | -26.114 | 2.5 | 1.86074 / 23 | element 6 |
| 12 | -14.932 | 0.9 | 1.7481 / 52.3 | element 7 |
| 13 | 43.5 | 0.16 | 1.49521 / 56.3 | element 8 |
| 14 | 36.157 | 0.1 | air | asphere |
| 15 | 30.717 | 5.6 | 1.6175 / 30.8 | element 9 |
| 16 | -18.277 | 1.1 | air |  |
| 17 | -14.706 | 1 | 1.84042 / 43.3 | element 10 |
| 18 | -25.603 | d18 | air |  |
| 19 | -25.963 | 0.9 | 1.80411 / 46.4 | element 11 |
| 20 | 45.823 | 2.45 | 1.86074 / 23 | element 12 |
| 21 | -222.186 | d21 | air |  |
| 22 | -65.33 | 2.65 | 1.4645 / 65.8 | element 13 |
| 23 | -31.045 | 0.1 | air |  |
| 24 | 63.336 | 3.85 | 1.4645 / 65.8 | element 14 |
| 25 | -120.217 | 0.1 | air |  |
| 26 | 56.003 | 7.55 | 1.4645 / 65.8 | element 15 |
| 27 | -35.53 | 1.7 | 1.84042 / 43.3 | element 16 |
| 28 | -82.313 | 35.63 | air |  |
| 29 | 36.469 | 6.4 | 1.4645 / 65.8 | element 17 |
| 30 | -55.715 | 0.7 | air |  |
| 31 | -78.614 | 1.5 | 1.86994 / 39.8 | element 18 |
| 32 | 27.358 | 7.2 | 1.4645 / 65.8 | element 19 |
| 33 | -51.893 | 0.1 | air |  |
| 34 | 208.934 | 5.3 | 1.51454 / 54.6 | element 20 |
| 35 | -27.295 | 1.5 | 1.86994 / 39.8 | element 21 |
| 36 | -83.523 | 0.1 | air |  |
| 37 | 29.518 | 4.6 | 1.4645 / 65.8 | element 22 |
| 38 | -907.535 | 10 | air |  |
| 39 | infinity | 30 | 1.60342 / 38.1 |  |
| 40 | infinity | 16.2 | 1.5168 / 64.1 |  |
| 41 | infinity | 1.33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 14 | 0 | -3.9671E-05 | -1.7847E-08 | -7.8052E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.75 | mm | 0.035 | printed | lens table of Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 40 | mm | 0.16 | printed | lens table of Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 127 | mm | 0.508 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
