# Zoom lens, 6 elements, 102 to 195 mm, f/4.6 to 5.8

- lens: US5786944A/embodiment-5
- source: US5786944A
- example: Embodiment 5, in text.md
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

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 6 elements and 2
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
| 1 | 102 | 4.6 | not given | 13.99 | 1 | 22.508 | 36.044076 |
| 2 | 140 | 5.8 | not given | 24.891 | 1 | 12.074 | 64.430013 |
| 3 | 195 | 5.8 | not given | 33.709 | 1 | 3.2 | 104.962564 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -399.243 | 2 | 1.74 / 28.26 | element 1 |
| 2 | 380.981 | 0.83 | air |  |
| 3 | 44.781 | 5 | 1.48749 / 70.44 | element 2 |
| 4 | -3060.443 | d4 | air |  |
| 5 | 26.97 | 5 | 1.71736 / 29.42 | element 3, asphere |
| 6 | 20.178 | 4.934 | air | asphere |
| 7 | -122.681 | 10.345 | 1.48749 / 70.44 | element 4 |
| 8 | -22.846 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -32.592 | 3 | 1.7552 / 27.51 | element 5 |
| 11 | -24.059 | 1.571 | air |  |
| 12 | -25.05 | 1 | 1.72 / 50.31 | element 6 |
| 13 | -249.468 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 5 | 0 | -2.6718E-05 | -1.052E-07 | -3.6923E-12 | -2.3644E-13 | 1.6385E-15 | 8.0357E-20 | 0 |
| 6 | 0 | -2.896E-05 | -1.7707E-07 | 4.7075E-10 | -3.0757E-12 | 1.2678E-14 | 0 | 1.7989E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 102 | mm | 0.408 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 140 | mm | 0.56 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 195 | mm | 0.78 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: r5 is printed as 29.970. With 26.970 all three printed focal lengths follow.
