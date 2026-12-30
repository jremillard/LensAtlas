# Zoom lens, 11 elements, 1 to 1.477 mm, f/3.5

- lens: US4159865A/embodiment-i
- source: US4159865A
- example: Embodiment I, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.477
- f_number: 3.5
- half_field_deg: 43 to 31.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system". It has 11 elements and one
aspheric surface. The focal length is 1 to 1.477 mm at f/3.5, with a half field of 43 to 31.7
degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d22 |
|---|---|---|---|---|---|
| 1 | 1 | 3.5 | 43 | 0.8868 | 1.532387 |
| 2 | 1.1667 | 3.5 | not given | 0.5009 | 1.659951 |
| 3 | 1.4774 | 3.5 | 31.7 | 0.04167 | 1.88103 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.62737 | 0.08333 | 1.62299 / 58.2 | element 1, asphere |
| 2 | 1.04256 | 0.51881 | air |  |
| 3 | 1.93277 | 0.1274 | 1.58267 / 46.4 | element 2 |
| 4 | 1.28198 | 0.17065 | air |  |
| 5 | 2.19293 | 0.12794 | 1.62299 / 58.2 | element 3 |
| 6 | 0.92838 | 0.09632 | air |  |
| 7 | 0.96092 | 0.17802 | 1.72 / 42.1 | element 4 |
| 8 | 2.14754 | d8 | air |  |
| 9 | 2.25698 | 0.08093 | 1.6393 / 44.9 | element 5 |
| 10 | 16.56349 | 0.0125 | air |  |
| 11 | 1.30828 | 0.11431 | 1.60311 / 60.7 | element 6 |
| 12 | 4.82481 | 0.13649 | air |  |
| 13 | infinity | 0.17346 | air | stop |
| 14 | 2.49549 | 0.1086 | 1.62299 / 58.2 | element 7 |
| 15 | -2.24538 | 0.075 | air |  |
| 16 | -0.88319 | 0.11667 | 1.62004 / 36.3 | element 8 |
| 17 | 1.53172 | 0.0625 | air |  |
| 18 | -2.54252 | 0.04167 | 1.80518 / 25.4 | element 9 |
| 19 | 2.38707 | 0.125 | 1.72 / 43.7 | element 10 |
| 20 | -0.94478 | 0.00833 | air |  |
| 21 | -6.06387 | 0.10417 | 1.7725 / 49.7 | element 11 |
| 22 | -1.61488 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.932E-02 | 1.01E-03 | 6.3508E-05 | 4.2858E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Embodiment I in text.md |
| f_2 | focal length | position 2 | 1.1667 | mm | 0.006 | printed | lens table of Embodiment I in text.md |
| f_3 | focal length | position 3 | 1.4774 | mm | 0.029 | printed | lens table of Embodiment I in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent calls 43 to 31.7 degrees the image angle, but they are the half field: only so the
  image has nearly the same height at both ends (0.93 and 0.91). In the other embodiments they are
  printed as the half angle.
- At position 3 the focal length calculated from the table is 1.6 % shorter than the printed 1.4774.
  The same is true for the other embodiment, so the printed spaces are kept.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
