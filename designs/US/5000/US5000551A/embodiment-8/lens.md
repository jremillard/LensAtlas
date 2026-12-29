# Zoom lens, 13 elements, 36.033 to 103.011 mm, f/3.6 to 4.6

- lens: US5000551A/embodiment-8
- source: US5000551A
- example: Embodiment 8, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.033 to 103.011
- f_number: 3.6 to 4.6
- half_field_deg: 32.35 to 11.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 13 elements and one aspheric
surface. The focal length is 36.033 to 103.011 mm at f/3.6 to 4.6, with a half field of 32.35 to
11.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 13. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d17 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 36.0327 | 3.6 | 32.35 | 1.3272 | 15.0199 | 8.8935 | 41.74261 |
| 2 | 60.0344 | not given | not given | 12.173 | 8.9324 | 7.5246 | 51.58697 |
| 3 | 103.0112 | 4.6 | 11.4 | 22.8825 | 2.9214 | 7.1646 | 60.07225 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 113.125 | 1.5 | 1.86074 / 23 | element 1 |
| 2 | 57.134 | 7.3 | 1.5186 / 69.9 | element 2 |
| 3 | -126.031 | 0.1 | air |  |
| 4 | 33.04 | 3.8 | 1.6516 / 58.5 | element 3 |
| 5 | 54.293 | d5 | air |  |
| 6 | 52.18 | 1.5 | 1.67025 / 57.5 | element 4, asphere |
| 7 | 12.713 | 5.1 | air |  |
| 8 | -24.918 | 1.1 | 1.7481 / 52.3 | element 5 |
| 9 | 32.898 | 2.3 | 1.86074 / 23 | element 6 |
| 10 | 167.263 | 0.1 | air |  |
| 11 | 27.406 | 1.9 | 1.80458 / 25.5 | element 7 |
| 12 | 52.45 | d12 | air |  |
| 13 | 51.155 | 3.5 | 1.5186 / 69.9 | element 8 |
| 14 | -38.045 | 0.1 | air |  |
| 15 | 20.881 | 6.2 | 1.50137 / 56.4 | element 9 |
| 16 | -21.302 | 3 | 1.80384 / 33.9 | element 10 |
| 17 | 64.699 | d17 | air |  |
| 18 | -7924.511 | 4.5 | 1.65844 / 50.8 | element 11 |
| 19 | -23.176 | 0.1 | air |  |
| 20 | 78.513 | 3.3 | 1.6228 / 57 | element 12 |
| 21 | -51.82 | 2.4 | air |  |
| 22 | -19.489 | 1.2 | 1.79631 / 40.9 | element 13 |
| 23 | -325.859 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -3.724E-06 | -6.826E-08 | 4.312E-10 | -1.677E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.0327 | mm | 0.144 | printed | lens table of Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 60.0344 | mm | 0.24 | printed | lens table of Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 103.0112 | mm | 0.412 | printed | lens table of Embodiment 8 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 41.7425 | mm | 0.167 | printed | lens table of Embodiment 8 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 51.5867 | mm | 0.206 | printed | lens table of Embodiment 8 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 60.072 | mm | 0.24 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent only says that it lies between the second and the third lens group. It does not
  say at what distance, so surface 13 next to it is used.
