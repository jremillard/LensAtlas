# Zoom viewfinder, angular magnification 0.38 to 1.81

- lens: US6560036B2/embodiment-5
- source: US6560036B2
- example: Embodiment 5, in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.38 to 1.81 times as large as
without it. The patent's title is "Real image type view finder". Prisms are listed as plane blocks
of glass, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3000 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 5.4 mm for
  drawings.
- Field: not given in the lens table.
- Image plane: none, the light leaves nearly parallel.

| position | angular magnification | d2 | d4 | d6 |
|---|---|---|---|---|
| 1 | 0.39 | 0.15 | 2.3818 | 10.9983 |
| 2 | not given | 4.3564 | 1.5422 | 7.6315 |
| 3 | 1.81 | 6.2304 | 7.1497 | 0.15 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.2219 | 2.0494 | 1.52542 / 57.86 |  |
| 2 | -16.3577 | d2 | air | asphere |
| 3 | -27.5035 | 0.8 | 1.58423 / 30.49 |  |
| 4 | 8.8491 | d4 | air | asphere |
| 5 | -6.1117 | 0.8 | 1.49235 / 57.86 | asphere |
| 6 | 169.3019 | d6 | air |  |
| 7 | 7.6182 | 3 | 1.52542 / 57.86 | asphere |
| 8 | -13.7657 | 0.3 | air | asphere |
| 9 | infinity | 19.8375 | 1.52542 / 55.78 |  |
| 10 | infinity | 3.0655 | air |  |
| 11 | infinity | 0 | air |  |
| 12 | 15.2764 | 29.35 | 1.52542 / 55.78 |  |
| 13 | infinity | 1.2 | air |  |
| 14 | 15.2205 | 2.1 | 1.49235 / 57.86 | asphere |
| 15 | -32 |  | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -5.3164 | 9.0709E-05 | 1.1923E-06 | -9.6583E-08 | 1.654E-09 |
| 4 | -1.5733 | -6.4161E-04 | -1.1889E-04 | 1.6807E-05 | -7.9022E-07 |
| 5 | 0.2689 | 6.34E-04 | -3.6063E-04 | 5.9007E-05 | -2.9721E-06 |
| 7 | -0.3158 | 7.9692E-05 | 2.9273E-05 | 7.935E-08 | -3.3333E-09 |
| 8 | -1.0279 | 8.3306E-04 | 2.9815E-05 | 0 | 0 |
| 14 | 1.5557 | -1.908E-04 | 9.3853E-06 | -5.3593E-07 | 8.4903E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.39 |  | 0.0083 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye 15 mm behind the last surface | 1.81 |  | 0.0072 | printed | head of the table |
| fe | focal length of surfaces 9 to 15 |  | 21 | mm | 0.084 | printed | printed with the table |
| f1 | focal length of surfaces 1 to 2 |  | 15.8448 | mm | 0.063 | printed | printed with the table |
| f2 | focal length of surfaces 3 to 4 |  | -11.3673 | mm | 0.045 | printed | printed with the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: the distance is not read from the patent. 3000 mm is taken because the light then leaves
  with nearly the same convergence at every position.
- The light leaves with a convergence of -0.80 dioptres (1/m; negative: as from an object in front
  of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.16 dioptres of that.
- The patent's table does not say where the eye is; 15 mm behind the last surface is a choice. It
  changes the last digit of the values only.
- The table was read by a program and not by a person.
