# Zoom lens, 9 elements, 5.97 to 16.88 mm, f/2.81 to 4.66

- lens: US6829102B2/embodiment-15
- source: US6829102B2
- example: Embodiment 15, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.97 to 16.88
- f_number: 2.81 to 4.66
- half_field_deg: 39.21 to 15.54
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, and camera and portable information
terminal for utilizing zoom lens". It has 9 elements and 4 aspheric surfaces. The focal length is
5.97 to 16.88 mm at f/2.81 to 4.66, with a half field of 39.21 to 15.54 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d15 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 5.97 | 2.81 | 39.21 | 19.62 | 5.13 | 3.985 | 1.001549 |
| 2 | 10.04 | not given | not given | 8 | 10.26 | 4.068 | 1.001795 |
| 3 | 16.88 | 4.66 | 15.54 | 1.5 | 19.82 | 3.162 | 1.001258 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.186 | 1.2 | 1.7725 / 49.62 | element 1 |
| 2 | 9.138 | 1.59 | air |  |
| 3 | 16.569 | 1.2 | 1.8061 / 40.74 | element 2 |
| 4 | 7.001 | 2.61 | air | asphere |
| 5 | 14.054 | 2.57 | 1.72825 / 28.32 | element 3 |
| 6 | -6480.584 | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 12.548 | 1.59 | 1.8061 / 40.73 | element 4, asphere |
| 9 | 93.134 | 1.12 | air |  |
| 10 | 7.535 | 1 | 1.6727 / 32.17 | element 5 |
| 11 | 5.016 | 2.38 | 1.48749 / 70.44 | element 6 |
| 12 | 21.358 | 0.8 | 1.80518 / 25.46 | element 7 |
| 13 | 6.355 | 0.63 | air |  |
| 14 | 39.415 | 1.91 | 1.48749 / 70.44 | element 8 |
| 15 | -12.173 | d15 | air | asphere |
| 16 | 14.553 | 1.9 | 1.5168 / 64.2 | element 9, asphere |
| 17 | 80.138 | d17 | air |  |
| 18 | infinity | 1.98 | 1.5168 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 4 | 0 | -3.95793E-04 | -5.46578E-06 | 2.4677E-08 | -4.03062E-09 | 8.48853E-11 | -3.59858E-12 | 9.71936E-14 | -1.29965E-15 |
| 8 | 0 | -7.11513E-05 | 2.25641E-07 | -2.93083E-08 | 5.82303E-10 | 0 | 0 | 0 | 0 |
| 15 | 0 | -6.85138E-05 | -6.23316E-06 | 4.84453E-08 | -2.39206E-08 | 0 | 0 | 0 | 0 |
| 16 | 0 | -4.26984E-05 | 6.66642E-06 | -4.21681E-07 | 1.42976E-08 | -1.82438E-10 | 0 | 0 | 0 |

| surface | A18 |
|---|---|
| 4 | -1.29965E-15 |
| 8 | 0 |
| 15 | 0 |
| 16 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.97 | mm | 0.0239 | printed | lens table of Embodiment 15 in text.md |
| f_2 | focal length | position 2 | 10.04 | mm | 0.0402 | printed | lens table of Embodiment 15 in text.md |
| f_3 | focal length | position 3 | 16.88 | mm | 0.0675 | printed | lens table of Embodiment 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
