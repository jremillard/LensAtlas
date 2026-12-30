# Zoom lens, 6 elements, 39.14 to 131.01 mm, f/4.8

- lens: US5760970A/embodiment-1
- source: US5760970A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.14 to 131.01
- f_number: 4.8
- half_field_deg: 28.3 to 9.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens of high magnification". It has 6
elements and 4 aspheric surfaces. The focal length is 39.14 to 131.01 mm at f/4.8, with a half field
of 28.3 to 9.5 degrees. The table gives 3 positions.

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
| 1 | 39.14 | 4.8 | 28.3 | 3.395 | 17.061 | 8.500721 |
| 2 | 68 | not given | 17.9 | 11.453 | 8.494 | 33.963472 |
| 3 | 131.01 | not given | 9.5 | 19.236 | 2.358 | 87.193745 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.936 | 4.64 | 1.84666 / 23.83 | element 1 |
| 2 | 17.482 | 0.1 | air |  |
| 3 | 11.704 | 2.657 | 1.51742 / 52.15 | element 2, asphere |
| 4 | 17.834 | d4 | air |  |
| 5 | infinity | 1.665 | air | stop |
| 6 | -10.533 | 2.79 | 1.834 / 37.34 | element 3 |
| 7 | -18.674 | 0.1 | air | asphere |
| 8 | 37.144 | 3.252 | 1.48749 / 70.44 | element 4 |
| 9 | -11.07 | d9 | air | asphere |
| 10 | -24.569 | 3.627 | 1.68893 / 31.16 | element 5 |
| 11 | -17.249 | 0.8 | air | asphere |
| 12 | -14.586 | 1.6 | 1.62041 / 60.34 | element 6 |
| 13 | 161.088 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.20357 | -1.43712E-06 | -6.25696E-08 | 1.19722E-09 | -1.00521E-11 |
| 7 | -1.61299 | 5.07692E-06 | 2.24129E-06 | -1.12258E-07 | 2.50172E-09 |
| 9 | -0.22677 | 4.73076E-05 | -1.82532E-06 | 1.07814E-07 | -2.25959E-09 |
| 11 | -0.45924 | -4.74635E-05 | 1.03391E-07 | -1.11913E-09 | 2.86572E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.14 | mm | 0.157 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.5 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 68 | mm | 0.272 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 33.963 | mm | 0.136 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 131.01 | mm | 0.524 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 87.202 | mm | 0.349 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
