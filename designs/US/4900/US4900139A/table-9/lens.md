# Projection television lens with a thin correction lens, 6 lenses, f = 135.05 mm

- lens: US4900139A/table-9
- source: US4900139A
- example: Table IX, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- f_number: 1.1
- half_field_deg: 23.0
- wavelength_um: 0.5876
- reading: AI

## Description

A fast lens for a projection television, by U.S. Precision Lens. It throws the picture of a small,
very bright picture tube onto a large screen; a set has three of them, for red, green and blue. Most
lenses are plastic with aspheric surfaces. One strong glass lens carries most of the power, so that
warmth hardly shifts the focus. The table runs from the screen to the tube.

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
- Half field: 23 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d2 | d12 |
|---|---|---|---|
| 1 | 135.05 | 50.38 | 11.31 |
| 2 | 134.33 | 46.44 | 4.99 |
| 3 | 133.74 | 43.38 | 0.86 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 178.554 | 13 | 1.491 / 57.2 | asphere |
| 2 | 2078.521 | d2 | air | asphere |
| 3 | -255.343 | 5.89 | 1.689 / 31.2 |  |
| 4 | 123.551 | 1.03 | air |  |
| 5 | 131.041 | 28.64 | 1.589 / 61.3 |  |
| 6 | -177.989 | 0.2 | air |  |
| 7 | 109.648 | 30.28 | 1.517 / 64.2 |  |
| 8 | -205.352 | 0.21 | air |  |
| 9 | 100.488 | 8.83 | 1.491 / 57.2 | asphere |
| 10 | 92.312 | 70.634 | air | asphere |
| 11 | -50.216 | 4 | 1.491 / 57.2 | asphere |
| 12 | -368.024 | d12 | air | asphere |
| 13 | infinity | -1.751949 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.388E-07 | -2.185E-11 | -9.592E-16 | -3.269E-19 | -1.475E-22 | 2.055E-26 |
| 2 | 0 | 6.584E-09 | -3.88E-12 | -1.779E-15 | -3.821E-19 | -4.385E-23 | 7.238E-27 |
| 9 | 0 | 3.096E-07 | 1.208E-10 | -9.276E-14 | 3.919E-17 | -1.022E-20 | 3.23E-25 |
| 10 | 0 | 4.304E-07 | -1.594E-11 | 1.444E-13 | -1.501E-16 | 6.239E-20 | -1.204E-23 |
| 11 | 0 | 1.151E-07 | 6.788E-11 | 4.601E-14 | 7.941E-17 | -4.504E-20 | 8.758E-24 |
| 12 | 0 | 8.256E-08 | -1.621E-10 | 1.331E-13 | -5.933E-17 | 1.571E-20 | -1.98E-24 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length, position 1 | 1 | 135.05 | mm | 0.54 | printed | Table IX in text.md |
| f_2 | focal length, position 2 | 2 | 134.33 | mm | 0.537 | printed | Table IX in text.md |
| f_3 | focal length, position 3 | 3 | 133.74 | mm | 0.535 | printed | Table IX in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The r^6 term of surface 1 is printed as +0.2185e-10. With this sign, the light at the edge of the
  lens misses the focus by 25 mm. With a minus sign, as in the other tables, all rays meet within
  about 1 mm. So the minus sign is used.
- The prints of this maker give the refractive index at the d line, but the printed focal length is
  the one for green light (e line, 546 nm), the main color of such a tube. With the index moved to
  the e line by the Abbe number (n + 0.24 (n - 1) / V) the calculated focal length is 135.1 mm. With
  the printed indices it is a little longer, that is the difference listed here.
- The table was read by an AI from the text of the patent and traced before it was taken.
