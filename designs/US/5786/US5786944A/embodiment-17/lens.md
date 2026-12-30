# Zoom lens, 6 elements, 82 to 158 mm, f/4.6 to 5.7

- lens: US5786944A/embodiment-17
- source: US5786944A
- example: Embodiment 17, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 82 to 158
- f_number: 4.6 to 5.7
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 6 elements and 3
aspheric surfaces. The focal length is 82 to 158 mm at f/4.6 to 5.7. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d15 |
|---|---|---|---|---|---|---|
| 1 | 82 | 4.6 | not given | 5.292 | 17.086 | 29.044393 |
| 2 | 120 | 5.2 | not given | 15.167 | 7.211 | 53.134285 |
| 3 | 158 | 5.7 | not given | 21.378 | 1 | 75.923906 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.719 | 7 | 1.6935 / 51.83 | element 1 |
| 2 | -146.346 | 1.18 | air |  |
| 3 | -117.052 | 1.98 | 1.80741 / 31.59 | element 2 |
| 4 | 45.312 | d4 | air |  |
| 5 | infinity | 0.86 | air |  |
| 6 | -36.255 | 1 | 1.78831 / 47.32 | element 3, asphere |
| 7 | -561.52 | 0.82 | air |  |
| 8 | infinity | 3.23 | air |  |
| 9 | 347.472 | 3.35 | 1.48749 / 70.44 | element 4 |
| 10 | -16.332 | 0.5 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | -85.73 | 1.79 | 1.7985 / 22.6 | element 5, asphere |
| 13 | -27.436 | 0.94 | air |  |
| 14 | -17.016 | 0.8 | 1.805 / 40.97 | element 6 |
| 15 | -259.281 | d15 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | -3.8332E-05 | 7.8074E-08 | -5.0818E-09 | 6.3173E-11 | -3.2902E-13 |
| 12 | 0 | -9.7551E-06 | 1.0049E-07 | 2.0604E-09 | -2.6332E-11 | 2.5959E-13 |
| 15 | 0 | -3.4091E-05 | 3.5339E-07 | -8.1651E-09 | 1.354E-10 | -8.0298E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82 | mm | 0.328 | printed | lens table of Embodiment 17 in text.md |
| f_2 | focal length | position 2 | 120 | mm | 0.48 | printed | lens table of Embodiment 17 in text.md |
| f_3 | focal length | position 3 | 158 | mm | 0.632 | printed | lens table of Embodiment 17 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The table marks two rows as "Stop", surfaces 5 and 11. Surface 11 is taken: with it the oblique
  beams at the short end are sharper, about ten times or more.
