# Projection television lens, 6 lenses, f = 61.6 mm

- lens: US5404246A/table-1
- source: US5404246A
- example: embodiment 1, example 1 (Table 1), in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.543
- reading: AI

## Description

A lens for a projection television, by Mitsubishi Electric. It throws the picture of a small, very
bright picture tube onto a large screen; a set has three of them, for red, green and blue. The glass
lenses carry most of the power; plastic lenses with aspheric surfaces correct the picture, so warmth
hardly shifts the focus. The table runs from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is for green light (543 nm); the Abbe number is as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 690.11 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 149.49 | 5 | 1.49174 / 55.4 | asphere |
| 2 | 236.37 | 10.31 | air | asphere |
| 3 | 58.05 | 4.63 | 1.49174 / 55.4 | asphere |
| 4 | 56.85 | 8.45 | air | asphere |
| 5 | 57.25 | 9.78 | 1.59161 / 61.3 |  |
| 6 | 155.36 | 2.2 | air |  |
| 7 | 75.45 | 12.63 | 1.59161 / 61.3 |  |
| 8 | -186.76 | 10.31 | air |  |
| 9 | -125.8 | 4.61 | 1.48919 / 55.4 | asphere |
| 10 | -73.37 | 21.96 | air | asphere |
| 11 | -36.44 | 4 | 1.50083 / 53.5 | asphere |
| 12 | -40.03 | 5 | 1.4208 / 73.2 | cooling liquid |
| 13 | infinity | 11 | 1.5658 / 55.2 | tube glass |
| 14 | -350 | 0 | air | inside of the tube, with the phosphor |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -11.012837 | -6.22232E-07 | -5.40405E-10 | 8.38308E-14 | 3.62492E-17 |
| 2 | 29.541618 | 9.22096E-07 | -2.14067E-10 | -2.2724E-13 | 1.20106E-16 |
| 3 | -0.117781 | 3.39056E-07 | -2.29966E-10 | 1.06975E-12 | -2.86155E-16 |
| 4 | -2.325795 | 9.13516E-09 | 1.74294E-11 | 1.72016E-12 | -4.09474E-16 |
| 9 | 6.468957 | -3.31225E-06 | 2.52771E-09 | 1.15166E-11 | -8.12458E-15 |
| 10 | 0.150805 | -4.58953E-08 | -4.20832E-11 | 1.67681E-11 | -1.03429E-14 |
| 11 | 0.416094 | -5.33721E-06 | 1.43299E-09 | 3.80931E-12 | -2.35491E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image, from the phosphor (last surface) |  | 0 | mm | 0.56 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The r^4 term of surface 1 is printed as -0.622232e-8. With -0.622232e-6, almost as in the similar
  Table 2, all rays meet within 0.6 mm; with the printed exponent they spread over 4 mm. So e-6 is
  used.
- The patent says only that these lenses have an F-number of 1 or less and a half field of 38
  degrees or more.
- The paraxial image lies 0.43 mm behind the phosphor. Rays further out meet closer to it.
- The table was read by an AI from the text of the patent and traced before it was taken.
