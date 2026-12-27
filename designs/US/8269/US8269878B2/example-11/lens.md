# Miniature camera lens, 5 elements, 4.6 mm

- lens: US8269878B2/example-11
- source: US8269878B2
- example: Example 11, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.6
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup apparatus and mobile terminal". It has 5 elements and 9 aspheric surfaces. The focal length
is 4.6 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 2.445 | 0.78 | 1.5447 / 56.2 | element 1 |
| 3 | -11.409 | 0.07 | air | asphere |
| 4 | 6.184 | 0.35 | 1.632 / 23.4 | element 2, asphere |
| 5 | 2.064 | 0.44 | air | asphere |
| 6 | 16.514 | 0.58 | 1.5447 / 56.2 | element 3, asphere |
| 7 | -40.318 | 0.33 | air | asphere |
| 8 | -22.031 | 1.09 | 1.5447 / 56.2 | element 4, asphere |
| 9 | -1.738 | 0.73 | air | asphere |
| 10 | -16.209 | 0.5 | 1.5447 / 56.2 | element 5, asphere |
| 11 | 1.75 | 0.6 | air | asphere |
| 12 | infinity | 0.15 | 1.5163 / 64.1 |  |
| 13 | infinity | 0.400354 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -31 | 2.7328E-02 | 1.1966E-03 | 2.91E-03 | 2.1339E-03 | 4.2425E-04 | -4.5296E-04 |
| 4 | 2.9989 | -4.3443E-02 | 2.5867E-02 | -3.8316E-03 | 3.6971E-03 | -1.6886E-03 | -7.6694E-04 |
| 5 | -6.3885 | -2.9279E-03 | 1.8318E-02 | -8.3248E-03 | 5.6376E-03 | -2.0547E-03 | 3.9571E-05 |
| 6 | 29 | -2.6312E-02 | 2.0648E-03 | 5.1607E-03 | 6.7073E-04 | 2.2844E-04 | -2.3941E-04 |
| 7 | 29 | -2.6519E-02 | -7.7065E-04 | 1.9234E-03 | 8.6691E-04 | 1.3548E-04 | -6.7858E-05 |
| 8 | -30.838 | 7.8863E-04 | 1.4268E-03 | 6.6303E-04 | -3.0077E-05 | -1.8786E-05 | -1.1717E-06 |
| 9 | -5.646 | -2.9285E-02 | 1.6408E-02 | -2.7466E-03 | 3.4675E-04 | -1.4412E-05 | -2.5625E-06 |
| 10 | 15.766 | -4.8178E-02 | 9.5145E-03 | -4.7897E-04 | -1.7233E-04 | 3.9375E-05 | -2.3703E-06 |
| 11 | -7.2315 | -2.9266E-02 | 5.9213E-03 | -9.1132E-04 | 8.5007E-05 | -4.7477E-06 | 1.2725E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.6 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.4 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
