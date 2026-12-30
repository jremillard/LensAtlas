# Zoom lens, 6 elements, 82 to 158 mm, f/4.6 to 5.7

- lens: US5786944A/embodiment-7
- source: US5786944A
- example: Embodiment 7, in text.md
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

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 6 elements and 4
aspheric surfaces. The focal length is 82 to 158 mm at f/4.6 to 5.7. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d9 | d13 |
|---|---|---|---|---|---|---|
| 1 | 82 | 4.6 | not given | 8.254 | 13.283 | 29.62713 |
| 2 | 120 | 5.2 | not given | 15.381 | 5.579 | 52.152615 |
| 3 | 158 | 5.7 | not given | 19.231 | 1 | 74.484333 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.101 | 5.52 | 1.713 / 53.93 | element 1 |
| 2 | -164.342 | 0.98 | air |  |
| 3 | -146.567 | 1.92 | 1.80741 / 31.59 | element 2 |
| 4 | 47.397 | d4 | air |  |
| 5 | infinity | 0.8 | air | stop |
| 6 | -58.62 | 1 | 1.85 / 40.04 | element 3, asphere |
| 7 | 170.198 | 5.32 | air | asphere |
| 8 | 1741.917 | 3.02 | 1.5168 / 64.2 | element 4 |
| 9 | -16.363 | d9 | air |  |
| 10 | -52.846 | 1.84 | 1.7985 / 22.6 | element 5, asphere |
| 11 | -18.357 | 0.45 | air |  |
| 12 | -14.861 | 0.75 | 1.805 / 40.97 | element 6 |
| 13 | 193.602 | d13 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 6 | 0 | -4.3351E-05 | 2.3167E-07 | -1.0817E-08 | 1.5377E-10 | -8.4872E-13 | 7.8185E-18 | 1.1566E-19 |
| 7 | 0 | -3.6494E-07 | 1.0444E-08 | 4.6241E-12 | -1.0907E-13 | -2.5801E-16 | -1.2835E-16 | 0 |
| 10 | 0 | -3.311E-05 | 2.943E-07 | 4.6163E-09 | -7.0917E-11 | 8.6252E-13 | 1.2445E-16 | 2.2007E-18 |
| 13 | 0 | -6.0404E-05 | 7.8833E-07 | -1.5752E-08 | 2.6799E-10 | -1.5938E-12 | 0 | -2.3419E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82 | mm | 0.328 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 120 | mm | 0.48 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 158 | mm | 0.632 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
