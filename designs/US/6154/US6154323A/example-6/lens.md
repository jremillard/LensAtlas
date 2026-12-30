# Compact zoom with a diffractive surface, 39.33 to 67.55 mm, example 6

- lens: US6154323A/example-6
- source: US6154323A
- example: Example 6, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.33 to 67.55
- f_number: 4.66 to 8
- half_field_deg: 28 to 17.75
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
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 |
|---|---|---|---|---|---|
| 1 | 39.33 | 4.66 | 28 | 10.06894 | 11.44 |
| 2 | 51.54 | 6.1 | 22.54 | 5.89116 | 24.47 |
| 3 | 67.55 | 8 | 17.75 | 2.7 | 41.56 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 112.18686 | 2 | 1.49241 / 57.66 | element 1, asphere |
| 2 | 463.61547 | 1.25172 | air | asphere |
| 3 | -238.87054 | 10.08442 | 1.51742 / 52.43 | element 2 |
| 4 | -14.5602 | 0 | 1001 / -3.45 | diffractive element |
| 5 | -14.55952 | 1 | air | asphere |
| 6 | infinity | d6 | air | stop |
| 7 | -33.56188 | 2.55867 | 1.49241 / 57.66 | element 3, asphere |
| 8 | -37.64112 | 0 | 1001 / -3.45 | diffractive element, asphere |
| 9 | -37.6448 | 5.19557 | air | asphere |
| 10 | -7.33628 | 1.5 | 1.51742 / 52.43 | element 4 |
| 11 | -14.19033 | d11 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -765.481 | -4.98245E-05 | 2.50831E-07 | -1.1157E-08 | 8.92588E-11 |
| 2 | -4209.15 | 4.31962E-07 | 2.71778E-06 | -4.89365E-08 | 5.00637E-10 |
| 5 | -0.000453438 | -2.56843E-08 | -4.65037E-11 | 4.82009E-12 | -1.04845E-13 |
| 7 | -92.7415 | -1.55026E-04 | 9.18635E-06 | -1.29538E-07 | 1.48684E-09 |
| 8 | 15.7553 | 4.28426E-05 | 5.61374E-08 | 3.04931E-09 | 1.27486E-10 |
| 9 | 15.7347 | 4.27774E-05 | 5.51436E-08 | 3.06281E-09 | 1.27023E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.33 | mm | 0.157 | printed | table |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 11.44 | mm | 0.157 | printed | table |
| f_2 | focal length | position 2 | 51.54 | mm | 0.206 | printed | table |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 24.47 | mm | 0.206 | printed | table |
| f_3 | focal length | position 3 | 67.55 | mm | 0.27 | printed | table |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 41.56 | mm | 0.27 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The power of the diffractive layer is 1000 times the small difference of the curvatures of its two
  sides. The last printed digit of these radii changes the focal length by some tenths of a percent,
  so small differences from the printed values are due to rounding.
- The table was read by an AI from the text of the patent and traced before it was taken.
