# Compact zoom with a diffractive surface, 39.34 to 126.06 mm, example 4

- lens: US6154323A/example-4
- source: US6154323A
- example: Example 4, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.34 to 126.06
- f_number: 3.6 to 11.54
- half_field_deg: 28.01 to 9.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for compact film cameras, by Olympus. It has a front group that gathers light and a rear
group that spreads it, and only the space between them changes. Two surfaces carry fine diffractive
patterns, whose color error has the opposite sign of that of glass, so that few elements are enough.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The diffractive surface is written as in the patent: a layer without thickness that has the index
  1001 at the d line (587.6 nm) and an Abbe number of -3.45. At another wavelength its index minus 1
  grows in proportion to the wavelength.

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d13 |
|---|---|---|---|---|---|
| 1 | 39.34 | 3.6 | 28.01 | 15.85172 | 8.5 |
| 2 | 74.99 | 6.86 | 15.91 | 6.4179 | 40.14 |
| 3 | 126.06 | 11.54 | 9.7 | 2.2 | 85.47 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.93378 | 2.5 | 1.7495 / 35.28 | element 1, asphere |
| 2 | 14.52044 | 2.13251 | air | asphere |
| 3 | 23.68137 | 1.5 | 1.52542 / 55.78 | element 2 |
| 4 | 23.68911 | 0 | 1001 / -3.45 | diffractive element |
| 5 | 23.68975 | 1 | air | asphere |
| 6 | 79.31825 | 3.19253 | 1.56384 / 60.67 | element 3 |
| 7 | -13.0868 | 1.7 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | -46.28467 | 3.2 | 1.52542 / 55.78 | element 4, asphere |
| 10 | -21.90258 | 0 | 1001 / -3.45 | diffractive element, asphere |
| 11 | -21.90309 | 4.12375 | air | asphere |
| 12 | -10.84945 | 1 | 1.6968 / 55.53 | element 5 |
| 13 | -56.22159 | d13 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.89831E-04 | -2.22516E-06 | 2.48012E-08 | -1.00512E-10 | -5.26201E-13 | 0 |
| 2 | 0 | -2.80786E-04 | -2.06248E-06 | 4.0618E-08 | 9.62828E-11 | -3.81457E-12 | 0 |
| 5 | 0 | 4.95144E-09 | -2.35989E-10 | 8.84465E-12 | -1.11437E-13 | 0 | 0 |
| 9 | 6.0886 | 6.91205E-05 | 4.14044E-07 | -5.08179E-08 | 1.35899E-09 | -1.38032E-11 | 5.27927E-14 |
| 10 | 0 | -2.31922E-05 | 1.66104E-06 | -9.16356E-08 | 1.80389E-09 | -1.60924E-11 | 5.56586E-14 |
| 11 | 0 | -2.31925E-05 | 1.66111E-06 | -9.16395E-08 | 1.80393E-09 | -1.60924E-11 | 5.56572E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.34 | mm | 0.157 | printed | table |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.5 | mm | 0.157 | printed | table |
| f_2 | focal length | position 2 | 74.99 | mm | 0.3 | printed | table |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 40.14 | mm | 0.3 | printed | table |
| f_3 | focal length | position 3 | 126.06 | mm | 0.504 | printed | table |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 85.47 | mm | 0.504 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the patent prints the exponent of the term A10 of surface 10 as 10^-8. 10^-9 is used:
  surface 11, the other side of the diffractive layer, has the same terms with 10^-9.
- The power of the diffractive layer is 1000 times the small difference of the curvatures of its two
  sides. The last printed digit of these radii changes the focal length by some tenths of a percent,
  so small differences from the printed values are due to rounding.
- Misprint: the patent prints the exponent of the term A6 of surface 9 as 10^-8. 10^-7 is used, close to
  the 2.93 x 10^-7 of the similar example 3. With it the middle of the picture at the long end is sharp to
  0.004 mm (root mean square) instead of 0.10 mm, and the edge at the short end lies 21.5 mm from the axis
  instead of 22.6 mm; the printed focal length and field want 21.6 mm in every position.
- The table was read by an AI from the text of the patent and traced before it was taken.
