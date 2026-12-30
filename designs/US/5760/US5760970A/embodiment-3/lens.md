# Zoom lens, 6 elements, 39.14 to 121.37 mm, f/5.1

- lens: US5760970A/embodiment-3
- source: US5760970A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.14 to 121.37
- f_number: 5.1
- half_field_deg: 28.3 to 10.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens of high magnification". It has 6
elements and 4 aspheric surfaces. The focal length is 39.14 to 121.37 mm at f/5.1, with a half field
of 28.3 to 10.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d13 |
|---|---|---|---|---|---|---|
| 1 | 39.14 | 5.1 | 28.3 | 3.346 | 16.592 | 8.500607 |
| 2 | 68 | not given | 17.9 | 11.676 | 8.07 | 33.169979 |
| 3 | 121.37 | not given | 10.2 | 18.391 | 2.395 | 77.061253 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.844 | 4.988 | 1.84666 / 23.83 | element 1 |
| 2 | 16.763 | 0.1 | air |  |
| 3 | 11.975 | 3.019 | 1.51742 / 52.15 | element 2, asphere |
| 4 | 20.687 | d4 | air |  |
| 5 | infinity | 1.63 | air | stop |
| 6 | -10.836 | 3.061 | 1.834 / 37.34 | element 3 |
| 7 | -18.768 | 0.1 | air | asphere |
| 8 | 37.205 | 3.362 | 1.48749 / 70.44 | element 4 |
| 9 | -11.718 | d9 | air | asphere |
| 10 | -24.468 | 3.497 | 1.68893 / 31.16 | element 5 |
| 11 | -17.624 | 0.8 | air | asphere |
| 12 | -14.815 | 1.6 | 1.62041 / 60.34 | element 6 |
| 13 | 171.662 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 |
|---|---|---|---|---|---|
| 3 | -0.17499 | -3.35963E-06 | -4.2207E-08 | 3.81779E-10 | -3.85675E-12 |
| 7 | -1.38792 | 6.65074E-07 | 1.84431E-06 | -8.77544E-08 | 1.86468E-09 |
| 9 | -0.24045 | 4.74892E-05 | -1.46334E-06 | 8.03472E-08 | -1.64987E-09 |
| 11 | -0.48159 | -4.72363E-05 | 9.95298E-08 | -1.01462E-09 | 2.78749E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.14 | mm | 0.157 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.5 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 68 | mm | 0.272 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 33.17 | mm | 0.133 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 121.37 | mm | 0.485 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 77.06 | mm | 0.308 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
