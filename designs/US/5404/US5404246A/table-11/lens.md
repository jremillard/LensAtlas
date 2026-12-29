# Projection television lens, 8 lenses, f = 225.26 mm

- lens: US5404246A/table-11
- source: US5404246A
- example: embodiment 5, example 1 (Table 11), in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 225.26
- f_number: 1.09
- half_field_deg: 24.0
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

- Object at a distance of 2750.201635 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 167.65468 | 31.605226 | 1.59149 / 61.3 |  |
| 2 | 622.3237 | 2.205591 | air |  |
| 3 | 268.86298 | 12 | 1.49413 / 55.4 | asphere |
| 4 | 483.70865 | 25.597503 | air | asphere |
| 5 | -1266.27954 | 7.36588 | 1.62421 / 36.3 |  |
| 6 | 146.44555 | 32.048865 | air |  |
| 7 | 189.32267 | 45 | 1.59149 / 61.3 |  |
| 8 | -293.96496 | 1.185383 | air |  |
| 9 | -385.27437 | 4 | 1.62421 / 36.3 |  |
| 10 | 1172.48926 | 16.134492 | air |  |
| 11 | 234.53532 | 45 | 1.59149 / 61.3 |  |
| 12 | -540.27013 | 82.658249 | air |  |
| 13 | -586.84532 | 18 | 1.49413 / 55.4 | asphere |
| 14 | -466.0697 | 35.56828 | air | asphere |
| 15 | -121.36842 | 6.388897 | 1.62421 / 36.3 |  |
| 16 | infinity | 15 | 1.40186 | cooling liquid |
| 17 | infinity | 11 | 1.53968 | tube glass |
| 18 | infinity | 0 | air | inside of the tube, with the phosphor |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1.687365 | -9.12506E-09 | 2.03544E-12 | 4.28183E-16 | -3.6383E-20 |
| 4 | -5 | 1.52974E-08 | 2.0886E-12 | 5.65702E-16 | -4.66508E-20 |
| 13 | 5 | -3.14076E-07 | -1.97298E-11 | -2.62972E-16 | -1.69916E-19 |
| 14 | 5 | -2.56971E-07 | -2.63674E-11 | 1.67385E-15 | -1.3942E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 225.26 | mm | 0.901 | printed | Table 11 in text.md |
| bf | paraxial image, from the phosphor (last surface) |  | 0 | mm | 0.37 | printed | Table 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The paraxial image lies 0.29 mm behind the phosphor. Rays further out meet closer to it.
- The table was read by an AI from the text of the patent and traced before it was taken.
