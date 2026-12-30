# Zoom lens, 6 elements, 5.43 to 10.34 mm, f/2.88 to 3.73

- lens: US6836375B1/example-1
- source: US6836375B1
- example: Example 1 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.43 to 10.34
- f_number: 2.88 to 3.73
- half_field_deg: 31.65 to 17.95
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
having the same". It has 6 elements and 3 aspheric surfaces. The focal length is 5.43 to 10.34 mm at
f/2.88 to 3.73, with a half field of 31.65 to 17.95 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 5.43 | 2.88 | 31.65 | 12.05 | 2.22 | 6 | 0.9351442 |
| 2 | 7.711 | not given | not given | 6.12 | 2.84 | 7.66 | 0.9343647 |
| 3 | 10.34 | 3.73 | 17.95 | 2.33 | 3.05 | 9.73 | 0.935463 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 116.419 | 1.2 | 1.80238 / 40.8 | element 1 |
| 2 | 4.201 | 1.44 | air | asphere |
| 3 | 7.675 | 1.6 | 1.84666 / 23.9 | element 2 |
| 4 | 28.541 | d4 | air |  |
| 5 | infinity | 0.7 | air | stop |
| 6 | 4.413 | 2 | 1.7433 / 49.3 | element 3, asphere |
| 7 | -25.261 | 0.2 | air |  |
| 8 | 273.988 | 0.7 | 1.83243 / 23.9 | element 4 |
| 9 | 4.671 | d9 | air | asphere |
| 10 | 70.604 | 1.2 | 1.603112 / 60.6 | element 5 |
| 11 | -8.797 | d11 | air |  |
| 12 | infinity | 2.5 | 1.51633 / 64.1 | element 6 |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -2.26263 | 2.59377E-03 | -5.89036E-05 | 1.17539E-06 | -4.95432E-09 |
| 6 | -0.0456915 | -2.60002E-04 | -1.5488E-05 | -6.2798E-06 | 4.305E-07 |
| 9 | 0 | 2.34846E-03 | 3.50345E-04 | -9.80826E-05 | 1.42504E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.43 | mm | 0.0217 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 10.34 | mm | 0.0414 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the aspheric term A8 of surface 6 is printed as -6.27980E-04. With it the
  light on the axis misses the focus by many millimetres; with E-06, which also follows the row of
  the other exponents, it focuses. -6.27980E-06 is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
