# Zoom lens, 10 elements, 1 to 24.92 mm, f/1.65 to 2.75

- lens: US6342973B1/example-5
- source: US6342973B1
- example: Numerical example 5, tables 14 to 16, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 24.92
- f_number: 1.65 to 2.75
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens". It has 10 elements and 2 aspheric
surfaces. The focal length is 1 to 24.92 mm at f/1.65 to 2.75. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d10 | d13 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.65 | 0.3108 | 11.0279 | 2.3605 | 2.3195 | 0.2999381 |
| 2 | 12.48 | 2.15 | 9.3259 | 2.0129 | 1.1198 | 3.5403 | 0.2998894 |
| 3 | 24.92 | 2.75 | 10.4145 | 0.9242 | 2.7403 | 1.9527 | 0.2999744 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.7047 | 0.4212 | 1.84666 / 23.8 | element 1 |
| 2 | 9.4054 | 1.7993 | 1.48749 / 70.4 | element 2 |
| 3 | infinity | 0.0818 | air |  |
| 4 | 9.8552 | 1.2186 | 1.7725 / 49.6 | element 3 |
| 5 | 34.5954 | d5 | air |  |
| 6 | 13.372 | 0.2454 | 1.834 / 37.3 | element 4 |
| 7 | 1.832 | 1.1017 | air |  |
| 8 | -4.4982 | 0.2658 | 1.54814 / 45.8 | element 5 |
| 9 | 2.4536 | 0.8424 | 1.84666 / 23.8 | element 6 |
| 10 | 18.5122 | d10 | air |  |
| 11 | infinity | 0.5521 | air | stop |
| 12 | 4.5868 | 0.6543 | 1.58313 / 59.4 | element 7, asphere |
| 13 | -40.8929 | d13 | air |  |
| 14 | 6.2244 | 0.5234 | 1.58313 / 59.4 | element 8, asphere |
| 15 | -16.3735 | 0.6257 | 1.84666 / 23.8 | element 9 |
| 16 | 2.7112 | 0.9814 | 1.72342 / 38 | element 10 |
| 17 | -5.3161 | d17 | air |  |
| 18 | infinity | 0.9613 | 1.5168 / 64.2 | filter and cover as one block |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0 | -1.3192E-03 | -2.5167E-04 | 3.4464E-05 | -4.0494E-06 |
| 14 | 0 | -4.6104E-03 | -3.4146E-05 | 1.6459E-04 | -5.2188E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Numerical example 5, tables 14 to 16, in text.md |
| f_2 | focal length | position 2 | 12.48 | mm | 0.0499 | printed | Numerical example 5, tables 14 to 16, in text.md |
| f_3 | focal length | position 3 | 24.92 | mm | 0.0997 | printed | Numerical example 5, tables 14 to 16, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers are for a focal length of 1 at the wide end.
- The table was read by an AI from the text of the patent and traced before it was taken.
