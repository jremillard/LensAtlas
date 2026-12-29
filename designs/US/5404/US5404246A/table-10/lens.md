# Projection television lens, 8 lenses, f = 224.91 mm

- lens: US5404246A/table-10
- source: US5404246A
- example: embodiment 4, example 2 (Table 10), in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 224.91
- f_number: 1.08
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

- Object at a distance of 2750.758409 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 173.14426 | 35 | 1.59149 / 61.3 |  |
| 2 | 775.36441 | 2.205591 | air |  |
| 3 | 285.46023 | 12 | 1.49413 / 55.4 | asphere |
| 4 | 458.48797 | 24.169502 | air | asphere |
| 5 | -4040.5285 | 7.36588 | 1.62421 / 36.3 |  |
| 6 | 149.69856 | 31.93028 | air |  |
| 7 | 197.73486 | 43.502258 | 1.59149 / 61.3 |  |
| 8 | -269.39004 | 7.36588 | 1.62421 / 36.3 |  |
| 9 | 1401.66566 | 9.827972 | air |  |
| 10 | 291.8282 | 45 | 1.59149 / 61.3 |  |
| 11 | -314.5541 | 90.922822 | air |  |
| 12 | -1368.75226 | 12.95423 | 1.49413 / 55.4 | asphere |
| 13 | -875.33705 | 35.56828 | air | asphere |
| 14 | -120.2203 | 6.388897 | 1.62421 / 36.3 |  |
| 15 | infinity | 15 | 1.40186 | cooling liquid |
| 16 | infinity | 11 | 1.53968 | tube glass |
| 17 | infinity | 0 | air | inside of the tube, with the phosphor |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1.501775 | -7.20318E-09 | 2.55887E-12 | 4.93617E-16 | -4.01591E-20 |
| 4 | -3.694813 | 2.56139E-08 | 2.99889E-12 | 6.98495E-16 | -5.26378E-20 |
| 12 | 5 | -3.0129E-07 | -2.17093E-11 | 5.07382E-16 | -2.32243E-19 |
| 13 | -0.906433 | -2.49412E-07 | -2.56663E-11 | 8.50366E-16 | -1.29793E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 224.91 | mm | 0.9 | printed | Table 10 in text.md |
| bf | paraxial image, from the phosphor (last surface) |  | 0 | mm | 0.37 | printed | Table 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The paraxial image lies 0.28 mm behind the phosphor. Rays further out meet closer to it.
- The table was read by an AI from the text of the patent and traced before it was taken.
