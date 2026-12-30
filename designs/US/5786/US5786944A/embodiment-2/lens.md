# Zoom lens, 6 elements, 102 to 195 mm, f/4.6 to 5.8

- lens: US5786944A/embodiment-2
- source: US5786944A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 102 to 195
- f_number: 4.6 to 5.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 6 elements and 5
aspheric surfaces. The focal length is 102 to 195 mm at f/4.6 to 5.8. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d9 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 102 | 4.6 | not given | 13.91 | 1 | 22.457 | 36.450038 |
| 2 | 140 | 5.8 | not given | 26.089 | 1 | 12.083 | 64.768207 |
| 3 | 195 | 5.8 | not given | 35.789 | 1 | 3.2 | 105.289536 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -34.837 | 2 | 1.74 / 28.26 | element 1, asphere |
| 2 | -43.462 | 0.971 | air |  |
| 3 | 54.296 | 5 | 1.48749 / 70.44 | element 2 |
| 4 | -263.35 | d4 | air |  |
| 5 | 27.536 | 5 | 1.71736 / 29.42 | element 3, asphere |
| 6 | 20.556 | 4.934 | air | asphere |
| 7 | -494.824 | 9.798 | 1.48749 / 70.44 | element 4 |
| 8 | -26.145 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -26.328 | 3 | 1.84666 / 23.82 | element 5, asphere |
| 11 | -25.666 | 2.5 | air | asphere |
| 12 | -28.697 | 1 | 1.618 / 63.39 | element 6 |
| 13 | -220.191 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 0 | 1.3697E-06 | 0 | -8.3104E-11 | 0 | 1.5066E-12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 5 | 0 | 0 | -2.7994E-05 | 0 | -9.6492E-08 | 0 | 4.3136E-10 | 0 | -3.028E-12 | 0 | 7.0736E-15 | 0 | 0 | 0 | 0 |
| 6 | 0 | 0 | -3.3938E-05 | 0 | -1.2393E-07 | 0 | 4.3751E-10 | 0 | -3.678E-12 | 0 | 1.1085E-14 | 0 | 8.0357E-20 | 0 | 1.7989E-21 |
| 10 | 0 | -8.6906E-05 | 2.5404E-05 | -2.8828E-06 | 1.3116E-07 | 1.1429E-09 | -4.3197E-10 | -1.6606E-12 | 3.2991E-13 | 7.7273E-15 | 4.5988E-15 | 1.4722E-19 | 7.8203E-20 | 6.1697E-21 | 3.5458E-22 |
| 11 | 0 | -6.519E-05 | 1.3693E-05 | -1.0867E-06 | -1.2995E-08 | 7.709E-10 | 1.5613E-10 | -8.2346E-12 | -1.6902E-13 | 2.9893E-14 | 3.522E-16 | -3.8277E-19 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 102 | mm | 0.408 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 140 | mm | 0.56 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 195 | mm | 0.78 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
