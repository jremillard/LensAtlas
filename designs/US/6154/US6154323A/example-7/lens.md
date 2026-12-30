# Compact zoom with a diffractive surface, 39.33 to 101.32 mm, example 7

- lens: US6154323A/example-7
- source: US6154323A
- example: Example 7, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.33 to 101.32
- f_number: 4.66 to 9.21
- half_field_deg: 27.98 to 12.02
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for compact film cameras, by Olympus. It has a front group that gathers light and a rear
group that spreads it, and only the space between them changes. One surface carries a fine
diffractive pattern, whose color error has the opposite sign of that of glass, so that few elements
are enough.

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
| 1 | 39.33 | 4.66 | 27.98 | 12.6624 | 8.8 |
| 2 | 63.12 | 6.55 | 18.71 | 6.52561 | 30.02 |
| 3 | 101.32 | 9.21 | 12.02 | 2.7 | 64.09 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.12904 | 2 | 1.49241 / 57.66 | element 1, asphere |
| 2 | 148.52362 | 1.75794 | air | asphere |
| 3 | -189.38481 | 2.05117 | 1.60562 / 43.7 | element 2 |
| 4 | 9.92073 | 10.5814 | 1.56384 / 60.67 | element 3 |
| 5 | -13.73034 | 1 | air |  |
| 6 | infinity | d6 | air | stop |
| 7 | -49.84574 | 2 | 1.49241 / 57.66 | element 4, asphere |
| 8 | -75.83966 | 6.23613 | air | asphere |
| 9 | -8.53218 | 0 | 1001 / -3.45 | diffractive element, asphere |
| 10 | -8.53224 | 1.5 | 1.51633 / 64.14 | element 5 |
| 11 | -22.87514 | d11 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 70.7311 | -2.29425E-05 | 3.74612E-07 | -7.53021E-10 | -8.85595E-11 |
| 2 | 363.26 | 8.89825E-05 | 1.03603E-06 | 5.369E-09 | -1.11943E-10 |
| 7 | -109.913 | 6.23E-05 | 9.88073E-07 | -8.80801E-09 | 2.60162E-10 |
| 8 | -61.0569 | 6.53091E-05 | -1.41518E-06 | 6.91849E-09 | 9.95723E-11 |
| 9 | 0 | 8.58424E-09 | 2.22881E-10 | -9.27162E-12 | 1.01544E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.33 | mm | 0.157 | printed | table |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.8 | mm | 0.157 | printed | table |
| f_2 | focal length | position 2 | 63.12 | mm | 0.252 | printed | table |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 30.02 | mm | 0.252 | printed | table |
| f_3 | focal length | position 3 | 101.32 | mm | 0.405 | printed | table |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 64.09 | mm | 0.405 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: for surface 2 the patent prints d = 1.175794 and then an index of 1.75794, without an
  Abbe number. Surface 2 has air behind it, so the index is left out. 1.75794 is taken as the
  distance; 1.175794 fits the printed focal lengths and image distances about equally well.
- The power of the diffractive layer is 1000 times the small difference of the curvatures of its two
  sides. The last printed digit of these radii changes the focal length by some tenths of a percent,
  so small differences from the printed values are due to rounding.
- The table was read by an AI from the text of the patent and traced before it was taken.
