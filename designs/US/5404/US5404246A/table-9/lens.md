# Projection television lens, 8 lenses, f = 225.36 mm

- lens: US5404246A/table-9
- source: US5404246A
- example: embodiment 4, example 1 (Table 9), in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 225.36
- f_number: 1.08
- half_field_deg: 23.9
- wavelength_um: 0.545
- reading: AI

## Description

A lens for a projection television, by Mitsubishi Electric. It throws the picture of a small, very
bright picture tube onto a large screen; a set has three of them, for red, green and blue. The glass
lenses carry most of the power; plastic lenses with aspheric surfaces correct the picture, so warmth
hardly shifts the focus. The table runs from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is for green light (545 nm); the Abbe number is as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2754.098429 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 165.9064 | 39.700202 | 1.59149 / 61.3 |  |
| 2 | 895.79799 | 2.205591 | air |  |
| 3 | 298.5053 | 12 | 1.49413 / 55.4 | asphere |
| 4 | 447.97399 | 24.895314 | air | asphere |
| 5 | -2199.11714 | 7.36588 | 1.62421 / 36.3 |  |
| 6 | 144.77114 | 31.62508 | air |  |
| 7 | 188.38406 | 42.021223 | 1.59149 / 61.3 |  |
| 8 | -279.03809 | 7.36588 | 1.62421 / 36.3 |  |
| 9 | 1266.99646 | 10.580608 | air |  |
| 10 | 278.07027 | 40 | 1.59149 / 61.3 |  |
| 11 | -339.43167 | 86.683878 | air |  |
| 12 | -2258.5105 | 14.460738 | 1.49413 / 55.4 | asphere |
| 13 | -929.30464 | 35.56828 | air | asphere |
| 14 | -120.0091 | 6.388897 | 1.62421 / 36.3 |  |
| 15 | infinity | 15 | 1.40186 | cooling liquid |
| 16 | infinity | 11 | 1.53968 | tube glass |
| 17 | infinity | 0 | air | inside of the tube, with the phosphor |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1.736694 | -7.91112E-09 | 2.87087E-12 | 4.96284E-16 | -3.91706E-20 |
| 4 | -5 | 2.83023E-08 | 3.30232E-12 | 7.43532E-16 | -5.32813E-20 |
| 12 | -5 | -2.90845E-07 | -2.16409E-11 | 1.12558E-16 | -2.83383E-19 |
| 13 | -5 | -2.46459E-07 | -2.37884E-11 | 4.72641E-16 | -1.17214E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 225.36 | mm | 0.901 | printed | Table 9 in text.md |
| bf | paraxial image, from the phosphor (last surface) |  | 0 | mm | 0.37 | printed | Table 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic constant of surface 4 is printed as 5.000000. With -5, as in Tables 11 and 12, all rays
  meet within 0.4 mm; with +5 they spread over 12 mm. So the minus sign is used.
- The paraxial image lies 0.29 mm behind the phosphor. Rays further out meet closer to it.
- The table was read by an AI from the text of the patent and traced before it was taken.
