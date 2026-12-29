# Zoom lens, 5 elements, 36 to 68 mm, f/4.6 to 5.7

- lens: US5283693A/embodiment-29-lens-table-29
- source: US5283693A
- example: Embodiment 29 lens table 29, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 68
- f_number: 4.6 to 5.7
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system". It has 5
elements and 8 aspheric surfaces. The focal length is 36 to 68 mm at f/4.6 to 5.7. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 36 | 4.6 | not given | 17.847 | 8.55 | 35.478249 |
| 2 | 49.5 | 5.2 | not given | 8.383 | 18.092 | 35.479641 |
| 3 | 68 | 5.7 | not given | 1.5 | 31.201 | 35.480844 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 523.412 | 1.503 | 1.765 / 46.25 | element 1, asphere |
| 2 | 17.938 | 4.527 | air |  |
| 3 | 41.257 | 4.067 | 1.7552 / 27.51 | element 2, asphere |
| 4 | 141.663 | d4 | air | asphere |
| 5 | infinity | 3 | air | stop |
| 6 | 14.042 | 6.062 | 1.5817 / 69.75 | element 3, asphere |
| 7 | -172.056 | 4.309 | air |  |
| 8 | -56.509 | 2.873 | 1.84666 / 23.82 | element 4, asphere |
| 9 | 552.544 | d9 | air | asphere |
| 10 | 27.467 | 2 | 1.7552 / 27.51 | element 5, asphere |
| 11 | 23.602 | d11 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 2.7822E-05 | -1.8778E-07 | 1.7125E-09 | -5.53E-12 | 8.9015E-15 |
| 3 | 0 | -8.8818E-05 | 3.5151E-08 | -3.203E-09 | -1.4464E-11 | -9.6551E-15 |
| 4 | 0 | -8.3456E-05 | 1.9935E-07 | -7.6025E-09 | 5.7417E-11 | -2.2543E-13 |
| 6 | 0 | -9.0151E-06 | -3.3757E-08 | 5.1608E-10 | -6.8367E-12 | 4.805E-14 |
| 8 | 0 | 6.4998E-05 | 7.94E-08 | -5.9785E-09 | -1.5563E-12 | -1.4159E-13 |
| 9 | 0 | 1.4246E-04 | 3.5522E-07 | 2.1568E-09 | -1.7099E-11 | -4.1025E-13 |
| 10 | 0 | -2.5095E-06 | 8.2889E-08 | -4.5433E-10 | -1.4266E-12 | 1.2531E-14 |
| 11 | 0 | 2.0154E-06 | -7.5372E-10 | 2.912E-10 | -4.3587E-12 | 1.3713E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Embodiment 29 lens table 29 in text.md |
| f_2 | focal length | position 2 | 49.5 | mm | 0.198 | printed | lens table of Embodiment 29 lens table 29 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | lens table of Embodiment 29 lens table 29 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent gives the number 29 to this table and to the one before it. This is the second of the
  two.
