# Zoom lens, 7 elements, 39.137 to 101.838 mm, f/4.6

- lens: US5576891A/embodiment-8
- source: US5576891A
- example: Embodiment 8, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.137 to 101.838
- f_number: 4.6
- half_field_deg: 28.4 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens using a first lens group having a
positive focal length and a second lens group having a negative focal length". It has 7 elements and
2 aspheric surfaces. The focal length is 39.137 to 101.838 mm at f/4.6, with a half field of 28.4 to
12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d14 |
|---|---|---|---|---|---|
| 1 | 39.137 | 4.6 | 28.4 | 15.92 | 6.99374 |
| 2 | 63.158 | not given | not given | 7.63 | 30.692033 |
| 3 | 101.838 | not given | 12 | 2.5 | 68.839416 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.612 | 2.18 | 1.56732 / 42.84 | element 1 |
| 2 | 23.137 | 1.98 | air |  |
| 3 | -17.968 | 1.5 | 1.835 / 42.98 | element 2 |
| 4 | 13.65 | 4.75 | 1.58913 / 61.25 | element 3 |
| 5 | -22.258 | 0.21 | air |  |
| 6 | 43.816 | 3.5 | 1.58319 / 59.46 | element 4, asphere |
| 7 | -18.685 | 0.5 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | -82.39 | 3.4 | 1.70154 / 41.15 | element 5 |
| 10 | -19.288 | 2.28 | air | asphere |
| 11 | -14.044 | 1.5 | 1.7433 / 49.22 | element 6 |
| 12 | -353.57 | 3.15 | air |  |
| 13 | -19.282 | 1.8 | 1.5168 / 64.2 | element 7 |
| 14 | -42.958 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 11.23828 | -2.90313E-05 | 0 | 0 | -1.01875E-12 |
| 10 | 0.39653 | -6.06292E-06 | -1.33434E-07 | 9.64736E-10 | -6.83045E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.137 | mm | 0.157 | printed | lens table of Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 63.158 | mm | 0.253 | printed | lens table of Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 101.838 | mm | 0.407 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
