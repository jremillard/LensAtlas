# Compact zoom with a diffractive surface, 39.36 to 125.89 mm, example 1

- lens: US6154323A/example-1
- source: US6154323A
- example: Example 1, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.36 to 125.89
- f_number: 3.6 to 11.51
- half_field_deg: 28.5 to 9.73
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
| 1 | 39.36 | 3.6 | 28.5 | 17.68931 | 8.5 |
| 2 | 75 | 6.86 | 15.95 | 6.981 | 41.83 |
| 3 | 125.89 | 11.51 | 9.73 | 2.2 | 89.44 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.43778 | 2.34531 | 1.762 / 40.1 | element 1, asphere |
| 2 | 17.7517 | 1.87953 | air | asphere |
| 3 | 131.8254 | 6.68204 | 1.56384 / 60.67 | element 2 |
| 4 | -13.01744 | 0 | 1001 / -3.45 | diffractive element |
| 5 | -13.01724 | 1.7 | air | asphere |
| 6 | infinity | d6 | air | stop |
| 7 | -83.31846 | 4.09863 | 1.51633 / 64.14 | element 3, asphere |
| 8 | -23.16017 | 3.49462 | air | asphere |
| 9 | -11.7368 | 1 | 1.6968 / 55.53 | element 4 |
| 10 | -95.27607 | 0 | 1001 / -3.45 | diffractive element |
| 11 | -95.2893 | d11 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.93456E-04 | -2.01608E-06 | 2.29935E-08 | 1.76308E-11 | -1.5384E-12 | 0 |
| 2 | 0 | -2.58599E-04 | -1.73858E-06 | 5.45977E-08 | -3.9006E-10 | 1.55649E-12 | 0 |
| 5 | 0 | 3.97545E-09 | -3.35484E-11 | 4.35752E-12 | -1.18204E-13 | 7.3289E-16 | 0 |
| 7 | 0 | 4.79239E-05 | 1.65566E-06 | -8.95464E-08 | 1.7508E-09 | -1.48472E-11 | 4.89661E-14 |
| 8 | 0 | -5.75669E-06 | 1.53306E-06 | -9.35844E-08 | 1.73099E-09 | -1.4368E-11 | 4.65373E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.36 | mm | 0.157 | printed | table |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.5 | mm | 0.157 | printed | table |
| f_2 | focal length | position 2 | 75 | mm | 0.3 | printed | table |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 41.83 | mm | 0.3 | printed | table |
| f_3 | focal length | position 3 | 125.89 | mm | 0.504 | printed | table |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 89.44 | mm | 0.504 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The power of the diffractive layer is 1000 times the small difference of the curvatures of its two
  sides. The last printed digit of these radii changes the focal length by some tenths of a percent,
  so small differences from the printed values are due to rounding.
- The table was read by an AI from the text of the patent and traced before it was taken.
