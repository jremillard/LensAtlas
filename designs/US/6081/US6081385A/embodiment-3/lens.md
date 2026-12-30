# Zoom lens, 15 elements, 22.5 to 215 mm, f/4.1 to 5.8

- lens: US6081385A/embodiment-3
- source: US6081385A
- example: TABLE 3 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 22.5 to 215
- f_number: 4.1 to 5.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Optical system design and production method". It
has 15 elements and 3 aspheric surfaces. The focal length is 22.5 to 215 mm at f/4.1 to 5.8. The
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
| 1 | 22.5 | 4.1 | 1.5 | 23.521 | 9.281 | 2.5 | 30.0972 |
| 2 | 68.2 | 5.2 | 26.164 | 11.891 | 2.619 | 18.435 | 41.98266 |
| 3 | 215 | 5.8 | 50.362 | 1.4 | 0.717 | 36.253 | 36.18289 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.048 | 1.029 | 1.80518 / 25.43 | element 1 |
| 2 | 57.119 | 6.629 | 1.4931 / 83.58 | element 2 |
| 3 | -686.945 | 0.1 | air |  |
| 4 | 51.762 | 4.088 | 1.4931 / 83.58 | element 3 |
| 5 | 135.089 | d5 | air |  |
| 6 | 77.308 | 0.878 | 1.691 / 54.75 | element 4 |
| 7 | 14.185 | 6.17 | air |  |
| 8 | -48.588 | 0.8 | 1.7545 / 51.57 | element 5 |
| 9 | 73.917 | 0.1 | air |  |
| 10 | 23.819 | 3.65 | 1.75 / 25.14 | element 6 |
| 11 | -75.534 | 2.701 | air |  |
| 12 | -29.293 | 0.8 | 1.7545 / 51.57 | element 7 |
| 13 | 78.141 | d13 | air |  |
| 14 | infinity | 0.1 | air | stop |
| 15 | 24.193 | 2.713 | 1.5168 / 64.2 | element 8 |
| 16 | -47.408 | 0.1 | air |  |
| 17 | 21.182 | 3.254 | 1.48749 / 70.44 | element 9 |
| 18 | 65.015 | 1.65 | air |  |
| 19 | -92.53 | 0.8 | 1.84666 / 23.82 | element 10 |
| 20 | 42.252 | d20 | air | asphere |
| 21 | 17.163 | 4.056 | 1.51742 / 52.15 | element 11 |
| 22 | -46.62 | 0.1 | air |  |
| 23 | 87.349 | 1.175 | 1.80518 / 25.43 | element 12 |
| 24 | 509.458 | 0.965 | air |  |
| 25 | 138.258 | 0.8 | 1.85 / 40.04 | element 13, asphere |
| 26 | 19.662 | 0.672 | air | asphere |
| 27 | 27.113 | 0.8 | 1.6228 / 56.88 | element 14 |
| 28 | 22.689 | d28 | air |  |
| 29 | 31.045 | 1.968 | 1.85 / 40.04 | element 15 |
| 30 | 41.969 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 20 | 0 | 1.8678882E-05 | -4.7853636E-08 | 3.7470232E-10 | 1.1785832E-11 | -1.6578337E-13 | 0 | 0 |
| 25 | 0 | 6.5904779E-06 | -1.3944774E-07 | -9.4140733E-09 | -2.3493494E-11 | 1.4565145E-12 | 2.5270598E-14 | -3.7388998E-16 |
| 26 | 0 | 4.9504291E-05 | 4.7600063E-07 | -1.7908974E-08 | -5.5364564E-11 | 3.2457935E-12 | 3.2959983E-14 | -6.2440082E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.5 | mm | 0.09 | printed | TABLE 3 in text.md |
| f_2 | focal length | position 2 | 68.2 | mm | 0.273 | printed | TABLE 3 in text.md |
| f_3 | focal length | position 3 | 215 | mm | 0.86 | printed | TABLE 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text of the patent has lost the minus signs of the exponents of the aspheric terms ("x 10^7"
  instead of 10^-7). With minus signs the light on the axis comes together at all three positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
