# Zoom projection lens, 18.4 to 30.3 mm

- lens: US7079324B2/example-2
- source: US7079324B2
- example: Table 3, in text.md
- type: zoom projection lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A wide zoom lens for projectors with liquid crystal panels, with plastic aspheres. The table runs
from the screen to the panel. By Canon.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 13.
- Aperture: see the table.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | object distance | d8 | d10 | d13 | d15 | d22 | F-number |
|---|---|---|---|---|---|---|---|
| 1 | 2100 | 9.1171 | 24.3229 | 1.6669 | 3.543 | 0.9 | 1.85 |
| 2 | 2100 | 1.6 | 0.6 | 9.7022 | 1.3552 | 26.2922 | 2.63 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.89556 | 2 | 1.84666 / 23.8 |  |
| 2 | 16.25391 | 7.2163 | air |  |
| 3 | 111.48919 | 3.2 | 1.52996 / 55.8 | asphere |
| 4 | 34.16444 | 5.942 | air | asphere |
| 5 | -30.03606 | 1.5 | 1.49700 / 81.6 |  |
| 6 | 44.97378 | 0.6576 | air |  |
| 7 | 52.13529 | 4.086 | 1.69895 / 30.1 |  |
| 8 | -249.08891 | d8 | air |  |
| 9 | 85.3129 | 4.0744 | 1.83400 / 37.2 |  |
| 10 | -84.49263 | d10 | air |  |
| 11 | 41.35398 | 4.0486 | 1.62588 / 35.7 |  |
| 12 | 4880.52702 | 14.3321 | air |  |
| 13 | infinity | d13 | air | aperture stop |
| 14 | -31.13904 | 1.5 | 1.78470 / 26.3 |  |
| 15 | -352.59772 | d15 | air |  |
| 16 | -185.1227 | 1.5 | 1.83400 / 37.2 |  |
| 17 | 26.58768 | 6.214 | 1.48749 / 70.2 |  |
| 18 | -47.64016 | 0.15 | air |  |
| 19 | 57.15633 | 8.0772 | 1.48749 / 70.2 |  |
| 20 | -31.01415 | 0.15 | air |  |
| 21 | -70.69805 | 4.3 | 1.52996 / 55.8 | asphere |
| 22 | -41.24778 | d22 | air | asphere |
| 23 | 70.17739 | 4.002 | 1.49700 / 81.6 |  |
| 24 | -514.06963 | 1.45 | air |  |
| 25 | infinity | 47 | 1.84666 / 23.8 |  |
| 26 | infinity | 3.4 | 1.51633 / 64.1 |  |
| 27 | infinity | 8.2055 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 49.23525 | 5.08871E-05 | -2.01623E-07 | 5.9412E-10 | -4.57829E-13 | -2.81211E-15 |
| 4 | 1.77287 | 3.74608E-05 | -2.49124E-07 | 6.11018E-10 | -1.31248E-12 | -2.88279E-15 |
| 21 | -1.35444 | -1.57784E-05 | -8.08535E-09 | 7.27328E-12 | 1.42953E-14 | 0 |
| 22 | -2.25517 | -1.52235E-05 | -8.49054E-09 | 2.09653E-11 | -1.04714E-13 | 5.99474E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.4 | mm | 0.0736 | printed | table header |
| f_2 | focal length | position 2 | 30.3 | mm | 0.0736 | printed | table header |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed focal lengths are for a far object, the printed distance of the screen is 2.1 m. The
  image of the near screen lies 0.05 to 0.11 mm behind the printed panel distance, equally in both
  positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
