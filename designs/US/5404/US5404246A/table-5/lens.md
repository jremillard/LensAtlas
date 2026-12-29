# Projection television lens, 9 lenses, f = 224.86 mm

- lens: US5404246A/table-5
- source: US5404246A
- example: embodiment 2, example 1 (Table 5), in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 224.86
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

- Object at a distance of 2726.590714 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 189.286 | 30.846431 | 1.59149 / 61.3 |  |
| 2 | 584.552 | 2.205591 | air |  |
| 3 | 403.26545 | 13.470827 | 1.49195 / 55.4 | asphere |
| 4 | 608.9192 | 28.939889 | air | asphere |
| 5 | -904.76 | 7.36588 | 1.62421 / 36.3 |  |
| 6 | 194.92 | 35.298798 | air |  |
| 7 | 270.6 | 32.587343 | 1.59149 / 61.3 |  |
| 8 | -633.716 | 3.034538 | air |  |
| 9 | 236.17 | 34.875504 | 1.59149 / 61.3 |  |
| 10 | -593.88 | 8.226973 | air |  |
| 11 | -568.84 | 14.064038 | 1.62421 / 36.3 |  |
| 12 | 260.44 | 6.771413 | air |  |
| 13 | 412.434 | 35 | 1.59149 / 61.3 |  |
| 14 | -282.19 | 77.387553 | air |  |
| 15 | -531.30067 | 16.337333 | 1.48937 / 55.4 | asphere |
| 16 | -537.19598 | 35.56828 | air | asphere |
| 17 | -126.718 | 6.388897 | 1.62421 / 36.3 |  |
| 18 | infinity | 15 | 1.40186 | cooling liquid |
| 19 | infinity | 11 | 1.53968 | tube glass |
| 20 | infinity | 0 | air | inside of the tube, with the phosphor |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 5 | 2.3291E-08 | 2.87592E-12 | 4.42108E-16 | -3.39607E-20 |
| 4 | 5 | 7.12284E-08 | 3.05053E-12 | 7.53804E-16 | -4.48638E-20 |
| 15 | 0.270342 | -2.6463E-07 | -1.44235E-11 | 4.06866E-16 | -1.55276E-19 |
| 16 | 1.821094 | -2.3629E-07 | -1.55106E-11 | 7.18309E-16 | -8.22644E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 224.86 | mm | 0.899 | printed | Table 5 in text.md |
| bf | paraxial image, from the phosphor (last surface) |  | 0 | mm | 0.36 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The paraxial image lies 0.28 mm behind the phosphor. Rays further out meet closer to it.
- The table was read by an AI from the text of the patent and traced before it was taken.
