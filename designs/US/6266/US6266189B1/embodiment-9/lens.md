# Zoom lens, 13 elements, 22.6 to 78 mm, f/4.1 to 6.2

- lens: US6266189B1/embodiment-9
- source: US6266189B1
- example: Embodiment 9, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 22.6 to 78
- f_number: 4.1 to 6.2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system having an image blur compensating
function". It has 13 elements and one aspheric surface. The focal length is 22.6 to 78 mm at f/4.1
to 6.2. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 22.6 | 4.1 | not given | 1.845 | 10.332 | 5.3 | 33.866503 |
| 2 | 50.5 | 5.45 | not given | 14.591 | 3.957 | 2.063 | 52.620251 |
| 3 | 78 | 6.2 | not given | 25.237 | 2 | 1 | 59.089402 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.769 | 1.3 | 1.8335 / 21 | element 1 |
| 2 | 45.196 | 6.55 | 1.58913 / 61.11 | element 2 |
| 3 | -397.682 | 0.1 | air |  |
| 4 | 36.176 | 4.25 | 1.713 / 53.93 | element 3 |
| 5 | 44.734 | d5 | air |  |
| 6 | 123.224 | 1.1 | 1.8042 / 46.5 | element 4 |
| 7 | 11.538 | 4.4 | air |  |
| 8 | -72.748 | 0.95 | 1.7545 / 51.57 | element 5 |
| 9 | 26.505 | 0.3 | air |  |
| 10 | 17.282 | 3.7 | 1.75 / 25.14 | element 6 |
| 11 | -51.639 | 0.94 | air |  |
| 12 | -28.103 | 1.3 | 1.6968 / 56.47 | element 7 |
| 13 | 64.162 | d13 | air | stop |
| 14 | infinity | 0.5 | air |  |
| 15 | 21.611 | 3.31 | 1.62041 / 60.29 | element 8 |
| 16 | -68.274 | 0.11 | air |  |
| 17 | 24.544 | 4.71 | 1.51742 / 52.15 | element 9 |
| 18 | -13.473 | 1.36 | 1.80741 / 31.59 | element 10 |
| 19 | 80.836 | d19 | air |  |
| 20 | 27.647 | 4.82 | 1.51823 / 58.96 | element 11 |
| 21 | -19.138 | 1.47 | air |  |
| 22 | 1610.591 | 0.1 | 1.5179 / 52.31 | element 12, asphere |
| 23 | -292.156 | 1.4 | 1.805 / 40.97 | element 13 |
| 24 | 42.444 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 22 | 0 | -1.0446E-04 | -3.4881E-07 | -5.6963E-10 | -1.4711E-11 | -8.9025E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.6 | mm | 0.0904 | printed | lens table of Embodiment 9 in text.md |
| f_2 | focal length | position 2 | 50.5 | mm | 0.202 | printed | lens table of Embodiment 9 in text.md |
| f_3 | focal length | position 3 | 78 | mm | 0.312 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
