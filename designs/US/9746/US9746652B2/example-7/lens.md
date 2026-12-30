# Projection zoom lens, 14 elements, 12.8 to 16.6 mm, f/2.56 to 3.35

- lens: US9746652B2/example-7
- source: US9746652B2
- example: Example 7, in text.md
- type: projection lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 12.8 to 16.6
- f_number: 2.56 to 3.35
- half_field_deg: 42.5 to 35.3
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Ricoh from the patent "Projection lens and image display device". It has
14 elements with 4 aspheric surfaces. The focal length is 12.8 to 16.6 mm at f/2.56 to 3.35, with a
half field of 42.5 to 35.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 23.
- F-number: not given in the lens table for every position. No expected value depends on it. Use
  F/2.56 for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d16 | d18 | d23 | d30 | d32 | object distance |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 12.8 | 2.56 | 42.5 | 4.86 | 5.68 | 6.02 | 0.87 | 33.23 | 0.1114417 | 1600 |
| 2 | not given | not given | not given | 5.69 | 2.85 | 4.28 | 1.36 | 36.49 | 0.07398972 | 1600 |
| 3 | 16.6 | 3.35 | 35.3 | 5.9 | 0.88 | 0.91 | 1.76 | 41.2 | -0.1747776 | 1600 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 87.318 | 2.3 | 1.804 / 46.6 |  |
| 2 | 35.166 | 9 | air |  |
| 3 | -29.857 | 5.11 | 1.53111 / 56.0 | asphere |
| 4 | -43.936 | 7.28 | air | asphere |
| 5 | infinity | 0 | air |  |
| 6 | infinity | 46 | 1.5168 / 64.2 | plane plate |
| 7 | infinity | 0 | air |  |
| 8 | infinity | 1.6 | 1.92286 / 20.9 |  |
| 9 | 62.673 | d9 | air |  |
| 10 | -117.557 | 5.94 | 1.8061 / 40.9 |  |
| 11 | -30.178 | 2.67 | air |  |
| 12 | -43.798 | 1.83 | 1.43875 / 94.9 |  |
| 13 | 19.821 | 4.86 | air |  |
| 14 | 367.02 | 7.45 | 1.64769 / 33.8 |  |
| 15 | -16.836 | 1.97 | 1.7725 / 49.6 |  |
| 16 | -1085.642 | d16 | air |  |
| 17 | 45.214 | 4.68 | 1.72 / 46.0 |  |
| 18 | 253.464 | d18 | air |  |
| 19 | 31.344 | 4.03 | 1.697 / 48.5 |  |
| 20 | 99.348 | 9.56 | air |  |
| 21 | 17.069 | 5.34 | 1.497 / 81.5 |  |
| 22 | -681.383 | 0.31 | air |  |
| 23 | infinity | d23 | air | stop |
| 24 | 86.8 | 1.61 | 1.834 / 37.3 |  |
| 25 | 9.856 | 5.4 | 1.48749 / 70.4 |  |
| 26 | -143.157 | 2.98 | air |  |
| 27 | -13.587 | 1.62 | 1.8 / 29.8 |  |
| 28 | -23.163 | 0.68 | air |  |
| 29 | -340.235 | 4.53 | 1.48749 / 70.4 | asphere |
| 30 | -16.779 | d30 | air | asphere |
| 31 | infinity | 1 | 1.5168 / 64.2 | plane plate |
| 32 | infinity | d32 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 7.77E-05 | -1.7991E-07 | 2.6477E-10 | 2.8644E-14 | -4.9544E-16 | 4.482E-19 | -7.2229E-23 |
| 4 | 0 | 6.2423E-05 | -9.2766E-08 | -1.1805E-10 | 6.02E-13 | 9.3768E-16 | -5.0296E-18 | 4.6836E-21 |
| 29 | 0 | 6.3345E-06 | 6.0431E-08 | 1.4554E-09 | -6.1156E-12 | 0 | 0 | 0 |
| 30 | 0 | 1.8106E-05 | 7.6636E-08 | 8.1885E-10 | -3.5099E-12 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.8 | mm | 0.64 | printed | Tables 25 to 27 |
| f_3 | focal length | position 3 | 16.6 | mm | 0.83 | printed | Tables 25 to 27 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Examples 1 and 4 are this lens at the wide end, with thicknesses rounded to 0.1.
- The formula printed for the aspheres is not the usual one: with k = 0 it would give a parabola.
  Rays come together only when k = 0 is taken as a sphere, so that is done here.
- The block of glass of 43 to 47 mm is a right-angle prism that folds the light; it is unfolded
  here.
- The patent focuses the lens at the wide end for screen distances of 770, 1600 and 6136. The space
  5 of 0 belongs to 1600.
- The table was read by an AI from the text of the patent and traced before it was taken.
