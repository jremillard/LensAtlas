# Zoom lens, 9 elements, 5.2 to 15 mm, f/2.8 to 4.2

- lens: US5969878A/example-2
- source: US5969878A
- example: Example 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.2 to 15
- f_number: 2.8 to 4.2
- half_field_deg: 32.9 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens system". It has 9 elements and 2
aspheric surfaces. The focal length is 5.2 to 15 mm at f/2.8 to 4.2, with a half field of 32.9 to 12
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d17 | d19 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 5.2 | 2.8 | 32.9 | 16.57 | 0.4 | 1 | 5.124575 |
| 2 | 8.8 | not given | not given | 7.03 | 5.12 | 1.3 | 5.128264 |
| 3 | 15 | 4.2 | 12 | 1.6 | 14.38 | 1.02 | 5.120049 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.424 | 1.96 | 1.6968 / 55.46 | element 1 |
| 2 | 6.106 | 2.44 | air |  |
| 3 | -73.56 | 0.8 | 1.6968 / 55.46 | element 2 |
| 4 | 9.657 | 1.8 | air |  |
| 5 | 20.027 | 1.22 | 1.82027 / 29.7 | element 3, asphere |
| 6 | -85.45 | d6 | air |  |
| 7 | infinity | 0.5 | air | stop |
| 8 | 7.944 | 1.59 | 1.58313 / 59.46 | element 4, asphere |
| 9 | 109.482 | 0.1 | air |  |
| 10 | 9.802 | 1.42 | 1.62299 / 58.12 | element 5 |
| 11 | 14.971 | 0.47 | air |  |
| 12 | 27.852 | 3.5 | 1.84666 / 23.78 | element 6 |
| 13 | 5.86 | 1.1 | air |  |
| 14 | -37.539 | 1.06 | 1.5168 / 64.2 | element 7 |
| 15 | -11.703 | 0.1 | air |  |
| 16 | 9.189 | 1.43 | 1.48749 / 70.44 | element 8 |
| 17 | 249.631 | d17 | air |  |
| 18 | 16.001 | 1.13 | 1.48749 / 70.44 | element 9 |
| 19 | -6562.634 | d19 | air |  |
| 20 | infinity | 2 | 1.5168 / 64.2 |  |
| 21 | infinity | 1.1 | 1.54072 / 47.2 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 2.34112 | 2.0408E-04 | -7.44541E-06 | 6.31926E-07 | -1.63835E-08 |
| 8 | -0.87529 | 9.21866E-06 | 2.11793E-06 | -9.4283E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.2 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 8.8 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 15 | mm | 0.06 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Added after a second look at the text: the aspheric terms that the first reading had lost (surface
  5: A6, A8, A10). Misprint corrected: A (A4) of surface 8 is printed as -9.21866 x 10^-6 and taken
  as +9.21866 x 10^-6. The rms radius of the light spot is then 0.002 mm or less at all positions,
  on the axis and in the field, instead of about 0.010.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
