# Compact zoom with a diffractive surface, 39.34 to 101.32 mm, example 8

- lens: US6154323A/example-8
- source: US6154323A
- example: Example 8, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.34 to 101.32
- f_number: 4.66 to 9.21
- half_field_deg: 28 to 12.03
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
| 1 | 39.34 | 4.66 | 28 | 13.55177 | 8.94 |
| 2 | 63.12 | 6.55 | 18.72 | 5.87277 | 32.89 |
| 3 | 101.32 | 9.21 | 12.03 | 1.08454 | 71.36 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 101.71139 | 2 | 1.49241 / 57.66 | element 1, asphere |
| 2 | 122.06236 | 6.15631 | air | asphere |
| 3 | 561.64371 | 1.5 | 1.62004 / 36.26 | element 2 |
| 4 | 18.20739 | 6.83336 | 1.52542 / 64.55 | element 3 |
| 5 | -13.60769 | 1 | air |  |
| 6 | infinity | d6 | air | stop |
| 7 | -30.54699 | 2 | 1.49241 / 57.66 | element 4, asphere |
| 8 | -30.0766 | 0 | 1001 / -3.45 | diffractive element, asphere |
| 9 | -30.0775 | 5.80226 | air | asphere |
| 10 | -9.41607 | 1.5 | 1.51633 / 64.14 | element 5 |
| 11 | -26.09511 | d11 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 81.9415 | 9.23105E-05 | 8.45423E-07 | 3.04438E-10 | -4.08688E-11 | -2.06011E-13 |
| 2 | 211.926 | 1.88966E-04 | 1.45638E-06 | 1.50672E-08 | -1.93638E-10 | 2.1775E-12 |
| 7 | -35.7756 | 2.77722E-05 | 7.6538E-07 | 4.06301E-09 | 5.59848E-11 | 0 |
| 8 | -28.146 | -8.30191E-06 | -1.91275E-07 | -4.57137E-10 | -1.08375E-10 | 0 |
| 9 | -28.1547 | -8.33838E-06 | -1.90523E-07 | -4.64562E-10 | -1.084E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.34 | mm | 0.157 | printed | table |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.94 | mm | 0.157 | printed | table |
| f_2 | focal length | position 2 | 63.12 | mm | 0.252 | printed | table |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 32.89 | mm | 0.252 | printed | table |
| f_3 | focal length | position 3 | 101.32 | mm | 0.405 | printed | table |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 71.36 | mm | 0.405 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the patent prints the term A10 of surface 9 without a minus sign. -1.084E-10 is used:
  surface 8, the other side of the diffractive layer, has -1.08375E-10, and only so the picture is
  sharp.
- The power of the diffractive layer is 1000 times the small difference of the curvatures of its two
  sides. The last printed digit of these radii changes the focal length by some tenths of a percent,
  so small differences from the printed values are due to rounding.
- Corner at the short end: the middle ray lands 19.2 mm from the axis, not 21.6 mm as in the other two
  positions, and the light there is blurred. The two sides of the diffractive layer have to differ by a
  tiny amount, and A10 of surface 9 has fewer digits (1.08400) than that of surface 8. With about
  -1.0823E-10 the corner is right and all positions are sharper. The printed value is kept.
- The table was read by an AI from the text of the patent and traced before it was taken.
