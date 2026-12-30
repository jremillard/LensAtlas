# Zoom lens for a camera, 13 elements, 36.29 to 193.26 mm, f/5.4 to 8.2

- lens: US5568321A/example-5
- source: US5568321A
- example: EXAMPLE 5, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 36.29 to 193.26
- f_number: 5.4 to 8.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon for a 35 mm camera, with a zoom ratio above 5. Four groups: positive, negative,
positive, positive. 13 elements, 1 aspheric surface. The last group carries the aspheric surface.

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

| position | focal length | F-number | d5 | d13 | d19 | d24 |
|---|---|---|---|---|---|---|
| 1 | 36.29 | 5.4 | 1.38 | 19.51 | 7.78 | 41.1217 |
| 2 | 193.26 | 8.2 | 22.88 | 1.09 | 4.74 | 71.0205 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.795 | 2.1 | 1.84666 / 23.8 | element 1 |
| 2 | 41.694 | 7.75 | 1.60311 / 60.7 | element 2 |
| 3 | -514.247 | 0.12 | air |  |
| 4 | 33.173 | 5.6 | 1.48749 / 70.2 | element 3 |
| 5 | 132.582 | d5 | air |  |
| 6 | 149.808 | 1.2 | 1.80400 / 46.6 | element 4 |
| 7 | 13.669 | 4.54 | air |  |
| 8 | -45.17 | 1.15 | 1.83481 / 42.7 | element 5 |
| 9 | 67.369 | 0.37 | air |  |
| 10 | 24.538 | 5.05 | 1.84666 / 23.9 | element 6 |
| 11 | -48.367 | 0.53 | air |  |
| 12 | -27.544 | 1.15 | 1.77250 / 49.6 | element 7 |
| 13 | 100.068 | d13 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 24.897 | 2.6 | 1.65160 / 58.5 | element 8 |
| 16 | -69.784 | 0.12 | air |  |
| 17 | 20.495 | 3.86 | 1.48749 / 70.2 | element 9 |
| 18 | -20.495 | 1.1 | 1.83400 / 37.2 | element 10 |
| 19 | 38.164 | d19 | air |  |
| 20 | 56.088 | 3 | 1.58313 / 59.4 | element 11 |
| 21 | -20.092 | 4.32 | air | asphere |
| 22 | -32.691 | 5.5 | 1.53256 / 45.9 | element 12 |
| 23 | -9.939 | 1.3 | 1.77250 / 49.6 | element 13 |
| 24 | -151.853 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 21 | 0 | 1.87375E-05 | -2.51628E-08 | -3.22516E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.29 | mm | 0.1452 | printed | lens table of EXAMPLE 5 in text.md |
| f_2 | focal length | position 2 | 193.26 | mm | 0.773 | printed | lens table of EXAMPLE 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The coefficients of the aspheric surface stand in the table behind the radius -20.0925. It belongs
  to surface 21, which carries the asterisk (radius -20.092). A is the conic constant, zero here,
  and B, C and D are A4, A6 and A8: with them the axis is sharp at both ends, without them it is
  blurred by 0.6 to 1.1 mm.
- The patent does not print the distance of the image. The last thickness is calculated: 41.122,
  71.020 mm at the 2 positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
