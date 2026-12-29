# Projection television lens, 9 lenses, f = 224.84 mm

- lens: US5404246A/table-6
- source: US5404246A
- example: embodiment 2, example 2 (Table 6), in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 224.84
- f_number: 1.09
- half_field_deg: 24.1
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

- Object at a distance of 2736.743053 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 180.39177 | 32.802875 | 1.59149 / 61.3 |  |
| 2 | 752.21962 | 2.205591 | air |  |
| 3 | 332.29388 | 12 | 1.49413 / 55.4 | asphere |
| 4 | 550.0062 | 23.699219 | air | asphere |
| 5 | -1835.35903 | 7.36588 | 1.62421 / 36.3 |  |
| 6 | 163.29793 | 39.763999 | air |  |
| 7 | 235.23342 | 30.699717 | 1.59149 / 61.3 |  |
| 8 | -9968.80675 | 5 | air |  |
| 9 | 295.3916 | 35 | 1.59149 / 61.3 |  |
| 10 | -398.57115 | 5.103304 | air |  |
| 11 | -524.56807 | 7.36588 | 1.62421 / 36.3 |  |
| 12 | 358.70769 | 6.160862 | air |  |
| 13 | 368.86416 | 35 | 1.59149 / 61.3 |  |
| 14 | -344.14859 | 82.092444 | air |  |
| 15 | -619.28043 | 12 | 1.49413 / 55.4 | asphere |
| 16 | -621.10919 | 35.56828 | air | asphere |
| 17 | -123.63279 | 6.388897 | 1.62421 / 36.3 |  |
| 18 | infinity | 15 | 1.40186 | cooling liquid |
| 19 | infinity | 11 | 1.53968 | tube glass |
| 20 | infinity | 0 | air | inside of the tube, with the phosphor |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1.759106 | -9.37794E-09 | 2.42698E-12 | 4.1435E-16 | -3.24464E-20 |
| 4 | -3.3191 | 2.11392E-08 | 2.81408E-12 | 5.8679E-16 | -4.26418E-20 |
| 15 | -5 | -3.25251E-07 | -1.94707E-11 | 1.50776E-16 | -1.07923E-19 |
| 16 | -5 | -2.78553E-07 | -2.63582E-11 | 1.68622E-15 | -1.19529E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 224.84 | mm | 0.899 | printed | Table 6 in text.md |
| bf | paraxial image, from the phosphor (last surface) |  | 0 | mm | 0.36 | printed | Table 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The paraxial image lies 0.28 mm behind the phosphor. Rays further out meet closer to it.
- The table was read by an AI from the text of the patent and traced before it was taken.
