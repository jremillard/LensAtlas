# Zoom lens, 8 elements, 39.1 to 178 mm, f/4.12 to 9.5

- lens: US6072637A/embodiment-6
- source: US6072637A
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.1 to 178
- f_number: 4.12 to 9.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 8 elements and 5
aspheric surfaces. The focal length is 39.1 to 178 mm at f/4.12 to 9.5. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d8 | d16 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 39.1 | 4.12 | not given | 3.24 | 9 | 24.11 | 8.106605 |
| 2 | 87.3 | 7 | not given | 19.24 | 6.712 | 10.676 | 38.816322 |
| 3 | 178 | 9.5 | not given | 36.24 | 1.137 | 2.5 | 74.552099 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.525 | 2.5 | 1.84666 / 23.82 | element 1 |
| 2 | 24.445 | 0.5 | air | asphere |
| 3 | 27.548 | 4.803 | 1.5168 / 64.2 | element 2 |
| 4 | 705.373 | d4 | air |  |
| 5 | -53.635 | 1.7 | 1.807 / 39.79 | element 3, asphere |
| 6 | 13.245 | 0.5 | air |  |
| 7 | 13.812 | 4.5 | 1.78472 / 25.75 | element 4 |
| 8 | 79.869 | d8 | air | asphere |
| 9 | infinity | 11 | 1.5168 / 64.2 |  |
| 10 | infinity | 0.7 | air |  |
| 11 | infinity | 0.5 | air | stop |
| 12 | 21.462 | 1.735 | 1.84666 / 23.82 | element 5 |
| 13 | 13.705 | 0.3 | air |  |
| 14 | 14.306 | 4.7 | 1.51728 / 69.43 | element 6 |
| 15 | -21.883 | 0.2 | air | asphere |
| 16 | infinity | d16 | air |  |
| 17 | -93.734 | 4.5 | 1.84666 / 23.82 | element 7, asphere |
| 18 | -26.808 | 3.5 | air | asphere |
| 19 | -14.422 | 1.2 | 1.744 / 44.93 | element 8 |
| 20 | 125.57 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | -9.3771E-07 | 9.8042E-09 | -1.5774E-10 | 9.5526E-13 | -2.1664E-15 |
| 5 | 0 | 1.6117E-05 | -8.2379E-09 | 4.7967E-10 | -2.3226E-12 | -2.7882E-15 |
| 8 | 0 | 2.8766E-05 | 3.1932E-08 | 2.3659E-09 | -1.1119E-11 | -3.0194E-14 |
| 15 | 0 | 1.0069E-05 | 4.2316E-07 | -1.6964E-08 | 2.2839E-10 | -4.6096E-14 |
| 17 | 0 | 6.1828E-06 | -1.1148E-07 | 3.4762E-09 | -1.6648E-11 | -4.2342E-15 |
| 18 | 0 | -1.5908E-05 | -1.3729E-07 | 1.7717E-09 | 5.6731E-12 | -9.101E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.1 | mm | 0.156 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 87.3 | mm | 0.349 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 178 | mm | 0.712 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprints corrected: the radii of surfaces 5 and 17 are printed as 53.635 and 93.734 and taken as
  -53.635 and -93.734 (signs lost). Only so the printed focal lengths follow in all three positions.
  The other embodiments have negative radii at both places.
- The patent heads the tables 6 to 10 all with "Embodiment 6". This is table 7, so it is most likely
  embodiment 7.
