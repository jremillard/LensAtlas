# Zoom lens, 5 elements, 6.1 to 17.5 mm, f/4.1 to 5.8

- lens: US5872660A/embodiment-2
- source: US5872660A
- example: Table 2, Second Embodiment in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.1 to 17.5
- f_number: 4.1 to 5.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Taking lens system". It has 5 elements and 4
aspheric surfaces. The focal length is 6.1 to 17.5 mm at f/4.1 to 5.8. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d9 | d13 |
|---|---|---|---|---|---|
| 1 | 6.1 | 4.1 | 16.006 | 3 | 1.255497 |
| 2 | 9.7 | 4.9 | 7.538 | 5.747 | 1.255917 |
| 3 | 17.5 | 5.8 | 1 | 11.784 | 1.254969 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.297 | 0.6 | 1.61293 / 36.96 | element 1 |
| 2 | 4.725 | 1.9 | air |  |
| 3 | 15.092 | 1.9 | 1.84666 / 23.82 | element 2, asphere |
| 4 | 39.019 | d4 | air | asphere |
| 5 | infinity | 0.8 | air | stop |
| 6 | 4.532 | 2.6 | 1.618 / 63.39 | element 3 |
| 7 | 182.262 | 1.5 | air |  |
| 8 | -4.478 | 1 | 1.84666 / 23.82 | element 4, asphere |
| 9 | -6.737 | d9 | air | asphere |
| 10 | infinity | 4.3 | 1.5168 / 64.2 | plane plate |
| 11 | infinity | 2.8 | air |  |
| 12 | infinity | 1.2 | 1.58913 / 61.11 | element 5 |
| 13 | -14.546 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | -9.523E-05 | 4.5464E-06 | 1.6971E-07 | 1.3904E-09 | 1.0324E-11 |
| 4 | 0 | -5.6546E-04 | -6.9129E-06 | -2.5933E-09 | -5.4702E-09 | -1.9302E-11 |
| 8 | 0 | 4.297E-03 | 2.9909E-04 | 8.568E-06 | 7.6361E-09 | 9.0722E-11 |
| 9 | 0 | 4.7258E-03 | 3.4027E-04 | 1.5656E-05 | 1.2088E-08 | 9.2646E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.1 | mm | 0.06 | printed | Table 2, Second Embodiment in text.md |
| f_2 | focal length | position 2 | 9.7 | mm | 0.06 | printed | Table 2, Second Embodiment in text.md |
| f_3 | focal length | position 3 | 17.5 | mm | 0.06 | printed | Table 2, Second Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the space after surface 6 is printed 3.600 and taken as 2.600. With it the
  image stays in place within 0.001 mm, the focal lengths follow (6.15, 9.70 and 17.50) and the
  printed ratios of the powers (-1.73, 2.35, 1.29 and 1.76) too. With the printed value the image
  moves by 1.1 mm.
- Misprints corrected: the terms A6 and A10 of surface 4 are printed -0.69129 x 10^-2 and -0.54702 x
  10^-5 and taken as 10^-5 and 10^-8, near those of the third embodiment. With them the light meets
  within 0.005 mm on the axis, as printed not within 0.1 mm. The powers of ten are the best of all
  that were tried, but the printed page was not seen.
- The table was read by an AI from the text of the patent and traced before it was taken.
