# Compact zoom with a diffractive surface, 39.33 to 67.55 mm, example 5

- lens: US6154323A/example-5
- source: US6154323A
- example: Example 5, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.33 to 67.55
- f_number: 4.66 to 8
- half_field_deg: 28.04 to 17.68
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
| 1 | 39.33 | 4.66 | 28.04 | 9.66639 | 10.86 |
| 2 | 51.54 | 6.1 | 22.49 | 5.71589 | 22.64 |
| 3 | 67.55 | 8 | 17.68 | 2.7 | 38.09 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.50291 | 2 | 1.49241 / 57.66 | element 1, asphere |
| 2 | 61.74751 | 3.5449 | air | asphere |
| 3 | 1526.90884 | 10.05703 | 1.51633 / 64.14 | element 2 |
| 4 | -14.47316 | 0 | 1001 / -3.45 | diffractive element |
| 5 | -14.47267 | 1 | air | asphere |
| 6 | infinity | d6 | air | stop |
| 7 | -39.63888 | 2 | 1.49241 / 57.66 | element 3, asphere |
| 8 | -39.66031 | 6.1061 | air | asphere |
| 9 | -8.66745 | 0 | 1001 / -3.45 | diffractive element |
| 10 | -8.66761 | 1.5 | 1.51633 / 64.14 | element 4 |
| 11 | -24.55864 | d11 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -18.859 | -5.26777E-06 | 2.22726E-07 | 8.86103E-10 | -3.3455E-11 |
| 2 | 50.847 | 5.74343E-05 | 2.27456E-07 | 1.25808E-08 | -9.76059E-11 |
| 5 | 7.81893e-05 | 1.07097E-08 | -3.17521E-10 | 2.2942E-11 | -5.12313E-13 |
| 7 | -106.045 | -7.41004E-05 | 3.70162E-06 | -1.86312E-08 | 1.36638E-10 |
| 8 | 15.7542 | 4.27535E-05 | 5.62595E-08 | 3.02944E-09 | 1.27472E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.33 | mm | 0.236 | printed | table |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 10.86 | mm | 0.275 | printed | table |
| f_2 | focal length | position 2 | 51.54 | mm | 0.309 | printed | table |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 22.64 | mm | 0.361 | printed | table |
| f_3 | focal length | position 3 | 67.55 | mm | 0.405 | printed | table |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 38.09 | mm | 0.473 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The power of the diffractive layer is 1000 times the small difference of the curvatures of its two
  sides. The last printed digit of these radii changes the focal length by some tenths of a percent,
  so small differences from the printed values are due to rounding.
- The table was read by an AI from the text of the patent and traced before it was taken.
