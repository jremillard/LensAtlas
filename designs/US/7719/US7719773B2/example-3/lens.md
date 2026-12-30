# Zoom lens, 13 elements, 5.2 to 35 mm, f/3.39 to 5.8

- lens: US7719773B2/example-3
- source: US7719773B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 5.2 to 35
- f_number: 3.39 to 5.8
- half_field_deg: 38.9 to 6.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens unit and imaging apparatus". It has 13
elements and 7 aspheric surfaces. The focal length is 5.2 to 35 mm at f/3.39 to 5.8, with a half
field of 38.9 to 6.8 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d14 | d15 | d22 | d24 | d26 | d32 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.2 | 3.39 | 38.9 | 1.30888 | 13.77021 | 11.76575 | 3.57353 | 2.67224 | 3.55702 | -0.005264 |
| 2 | 35 | 5.8 | 6.8 | 14.52007 | 0.55838 | 0.50038 | 14.83876 | 5.82142 | 0.40777 | -0.03987 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.03396 | 0.69892 | 1.92286 / 18.9 | element 1 |
| 2 | 10.76472 | 4.30259 | air | asphere |
| 3 | infinity | 8 | 1.883 / 40.76 |  |
| 4 | infinity | 8 | 1.883 / 40.76 |  |
| 5 | infinity | 1.75841 | air |  |
| 6 | 115.94523 | 2.93171 | 1.51633 / 64.14 | element 2 |
| 7 | -16.97664 | 0.09982 | air |  |
| 8 | 18.09178 | 1.82222 | 1.64 / 60.08 | element 3 |
| 9 | 47.88622 | d9 | air |  |
| 10 | -18.80287 | 0.8004 | 2.0033 / 28.27 | element 4 |
| 11 | 17.51536 | 1.31481 | air | asphere |
| 12 | -10.84426 | 0.8 | 1.58913 / 61.15 | element 5 |
| 13 | 30.97094 | 2.75616 | 1.92286 / 18.9 | element 6 |
| 14 | -19.18998 | d14 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 10.41903 | 2.52085 | 1.717 / 47.93 | element 7, asphere |
| 17 | 464.64637 | 4.42532 | air |  |
| 18 | 9.76213 | 2.75103 | 1.618 / 63.33 | element 8 |
| 19 | -9.30396 | 0.8 | 1.90366 / 31.32 | element 9 |
| 20 | 6.70577 | 0.55354 | air |  |
| 21 | 7.658 | 2.14226 | 1.48749 / 70.24 | element 10 |
| 22 | -40.70216 | d22 | air | asphere |
| 23 | 20.37002 | 0.79978 | 1.92286 / 18.9 | element 11 |
| 24 | 9.00942 | d24 | air | asphere |
| 25 | 30.29651 | 2.99986 | 1.48749 / 70.24 | element 12, asphere |
| 26 | -9.795 | d26 | air |  |
| 27 | -12.24779 | 0.80451 | 1.7725 / 49.6 | element 13, asphere |
| 28 | -16.18715 | 0.10004 | air |  |
| 29 | infinity | 0.3 | 1.523 / 58 |  |
| 30 | infinity | 0.1 | air |  |
| 31 | infinity | 0.5 | 1.5 / 64 |  |
| 32 | infinity | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -4.00372E-05 | -5.29555E-07 | 5.0962E-09 | -6.8425E-11 |
| 11 | 0 | -4.18732E-05 | 8.80211E-07 | -8.86591E-08 | 2.43942E-09 |
| 16 | 0 | -4.08532E-05 | 5.83588E-08 | -6.04882E-09 | 6.61854E-11 |
| 22 | 0 | 1.02687E-04 | -5.99383E-07 | -3.0147E-07 | 4.04148E-09 |
| 24 | 0 | 3.91184E-04 | 6.74675E-06 | 1.26729E-06 | -5.59803E-08 |
| 25 | 0 | 1.8446E-04 | 1.50591E-05 | 2.64295E-07 | -1.77378E-08 |
| 27 | 0 | 7.14836E-04 | -5.38187E-05 | 1.24153E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.2 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent also prints the spaces of an intermediate position, without its focal length: d9
  8.95756, d14 6.12143, d15 7.50884, d22 7.83025, d24 5.71149, d26 0.51762.
