# Projection television lens, 9 lenses, f = 224.83 mm

- lens: US5404246A/table-8
- source: US5404246A
- example: embodiment 3, example 2 (Table 8), in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 224.83
- f_number: 1.09
- half_field_deg: 24.2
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

- Object at a distance of 2730.373752 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 182.45451 | 27.873801 | 1.59149 / 61.3 |  |
| 2 | 593.44481 | 2.286111 | air |  |
| 3 | 325.04759 | 11.658987 | 1.49413 / 55.4 | asphere |
| 4 | 629.8184 | 28.054937 | air | asphere |
| 5 | -3737.84804 | 7.634789 | 1.62421 / 36.3 |  |
| 6 | 161.44717 | 36.694293 | air |  |
| 7 | 230.27617 | 35 | 1.59149 / 61.3 |  |
| 8 | -719.09399 | 2 | air |  |
| 9 | -1049.01365 | 4 | 1.62421 / 36.3 |  |
| 10 | 389.93816 | 5.627485 | air |  |
| 11 | 223.16635 | 34.701033 | 1.59149 / 61.3 |  |
| 12 | -4875.27084 | 15.640048 | air |  |
| 13 | 484.63235 | 35 | 1.59149 / 61.3 |  |
| 14 | -406.39555 | 79.882204 | air |  |
| 15 | -288.03631 | 14.451132 | 1.49413 / 55.4 | asphere |
| 16 | -287.25613 | 36.866788 | air | asphere |
| 17 | -117.88385 | 6.622139 | 1.62421 / 36.3 |  |
| 18 | infinity | 15.5925 | 1.40186 | cooling liquid |
| 19 | infinity | 11 | 1.53968 | tube glass |
| 20 | infinity | 0 | air | inside of the tube, with the phosphor |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 2.697278 | -8.95645E-09 | 6.3918E-12 | 1.31085E-16 | 1.41669E-20 |
| 4 | 5 | 2.85974E-08 | 8.45958E-12 | -4.81453E-17 | 3.63277E-20 |
| 15 | -4.855806 | -3.0176E-07 | -1.12892E-11 | -1.97328E-16 | -5.96707E-20 |
| 16 | -3.318269 | -2.46958E-07 | -1.3475E-11 | 5.87953E-16 | -6.14153E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 224.83 | mm | 0.899 | printed | Table 8 in text.md |
| bf | paraxial image, from the phosphor (last surface) |  | 0 | mm | 0.35 | printed | Table 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The paraxial image lies 0.27 mm behind the phosphor. Rays further out meet closer to it.
- The table was read by an AI from the text of the patent and traced before it was taken.
