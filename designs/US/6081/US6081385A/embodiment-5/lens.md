# Zoom lens, 15 elements, 22.5 to 215.01 mm, f/4.1 to 5.8

- lens: US6081385A/embodiment-5
- source: US6081385A
- example: TABLE 5 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 22.5 to 215.01
- f_number: 4.1 to 5.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Optical system design and production method". It
has 15 elements and 3 aspheric surfaces. The focal length is 22.5 to 215.01 mm at f/4.1 to 5.8. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d13 | d20 | d28 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 22.5 | 4.1 | 1.5 | 23.778 | 5 | 2.5 | 30.09681 |
| 2 | 68.2 | 5.2 | 27.727 | 12.929 | 0.731 | 15.493 | 40.99131 |
| 3 | 215.01 | 5.8 | 47.883 | 1.4 | 0.717 | 13.88 | 58.98396 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.031 | 0.9 | 1.80518 / 25.43 | element 1 |
| 2 | 58.244 | 8.632 | 1.4931 / 83.58 | element 2 |
| 3 | -578.162 | 0.1 | air |  |
| 4 | 50.487 | 5.067 | 1.4931 / 83.58 | element 3 |
| 5 | 130.665 | d5 | air |  |
| 6 | 54.141 | 0.9 | 1.691 / 54.75 | element 4 |
| 7 | 13.636 | 6.568 | air |  |
| 8 | -43.963 | 0.9 | 1.7545 / 51.57 | element 5 |
| 9 | 68.381 | 0.1 | air |  |
| 10 | 22.995 | 3.675 | 1.75 / 25.14 | element 6 |
| 11 | -76.156 | 1.991 | air |  |
| 12 | -27.803 | 0.9 | 1.7545 / 51.57 | element 7 |
| 13 | 76.918 | d13 | air |  |
| 14 | infinity | 0.1 | air | stop |
| 15 | 23.349 | 2.694 | 1.5168 / 64.2 | element 8 |
| 16 | -109.602 | 0.1 | air |  |
| 17 | 17.126 | 3.78 | 1.48749 / 70.44 | element 9 |
| 18 | 54.839 | 2.069 | air |  |
| 19 | 1000.17 | 0.96 | 1.84666 / 23.82 | element 10 |
| 20 | 26.326 | d20 | air | asphere |
| 21 | 16.45 | 3.458 | 1.51742 / 52.15 | element 11 |
| 22 | -41.645 | 0.1 | air |  |
| 23 | 107.729 | 1.269 | 1.80518 / 25.43 | element 12 |
| 24 | -234.94 | 0.678 | air |  |
| 25 | 308.495 | 0.9 | 1.85 / 40.04 | element 13, asphere |
| 26 | 19.631 | 1.743 | air | asphere |
| 27 | 34.18 | 0.9 | 1.6228 / 56.88 | element 14 |
| 28 | 28.353 | d28 | air |  |
| 29 | 27.227 | 1.641 | 1.85 / 40.04 | element 15 |
| 30 | 36.334 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 20 | 0 | 2.9375182E-05 | -6.1263568E-08 | 7.2651555E-10 | 1.4884299E-11 | -2.2214701E-13 | 0 | 0 |
| 25 | 0 | 5.9719107E-06 | -1.5750654E-07 | -7.6280738E-09 | -1.8941169E-11 | 1.2179777E-12 | 1.9818816E-14 | -3.5165979E-16 |
| 26 | 0 | 5.3641668E-05 | 6.4473049E-07 | -1.9461151E-08 | -4.2546389E-11 | 3.8972037E-12 | 3.8043446E-14 | -9.4934519E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.5 | mm | 0.09 | printed | TABLE 5 in text.md |
| f_2 | focal length | position 2 | 68.2 | mm | 0.273 | printed | TABLE 5 in text.md |
| f_3 | focal length | position 3 | 215.01 | mm | 0.86 | printed | TABLE 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text of the patent has lost the minus signs of the exponents of the aspheric terms ("x 10^7"
  instead of 10^-7). With minus signs the light on the axis comes together at all three positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
