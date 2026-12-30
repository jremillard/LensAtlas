# Zoom viewfinder, angular magnification 0.4 to 1.59

- lens: US6560036B2/embodiment-2
- source: US6560036B2
- example: Embodiment 2, in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.4 to 1.59 times as large as without
it. The patent's title is "Real image type view finder". Prisms are listed as plane blocks of glass,
so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2000 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 4.8 mm for
  drawings.
- Field: not given in the lens table.
- Image plane: none, the light leaves nearly parallel.

| position | angular magnification | d2 | d4 | d6 |
|---|---|---|---|---|
| 1 | 0.4 | 0.7237 | 2.9842 | 8.7131 |
| 2 | not given | 4.518 | 1.7016 | 6.2015 |
| 3 | 1.59 | 6.6291 | 4.7725 | 1.0193 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.7217 | 3.1342 | 1.49235 / 57.86 |  |
| 2 | -15.5867 | d2 | air | asphere |
| 3 | -14.2884 | 0.8 | 1.58423 / 30.49 |  |
| 4 | 9.3945 | d4 | air | asphere |
| 5 | -5.8792 | 0.72 | 1.49235 / 57.86 | asphere |
| 6 | infinity | d6 | air |  |
| 7 | 8.9005 | 3.1 | 1.49235 / 57.86 | asphere |
| 8 | -8.0221 | 0.3 | air | asphere |
| 9 | infinity | 19.8133 | 1.52542 / 55.78 |  |
| 10 | infinity | 3.0655 | air |  |
| 11 | infinity | 0 | air |  |
| 12 | 20.1127 | 29.35 | 1.52542 / 55.78 |  |
| 13 | infinity | 1.2 | air |  |
| 14 | 13.5416 | 2.1105 | 1.49235 / 57.86 | asphere |
| 15 | -44.0049 |  | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -5.1981 | 1.1712E-04 | 1.508E-07 | -6.9821E-08 | 1.2409E-09 |
| 4 | -1.0357 | -2.1676E-03 | 7.9331E-05 | -4.3248E-06 | -4.2958E-08 |
| 5 | -0.1064 | -8.1432E-04 | -6.6535E-05 | 4.9274E-06 | -2.1903E-07 |
| 7 | -1.4125 | -2.0404E-05 | 1.5401E-05 | 1.2201E-06 | 3.3333E-09 |
| 8 | -0.9964 | 4.592E-04 | -2.3832E-05 | 1.3183E-06 | 1.9887E-09 |
| 14 | 4.7904 | -3.5083E-04 | -3.911E-06 | 3.533E-08 | -1.0187E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.4 |  | 0.055 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye 15 mm behind the last surface | 1.59 |  | 0.0064 | printed | head of the table |
| f4 | focal length of surfaces 7 to 8 |  | 9.1412 | mm | 0.037 | printed | printed with the table |
| fe | focal length of surfaces 9 to 15 |  | 21.02 | mm | 0.084 | printed | printed with the table |
| f1 | focal length of surfaces 1 to 2 |  | 15.9203 | mm | 0.064 | printed | printed with the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: the distance is not read from the patent. 2000 mm is taken because the light then leaves
  with nearly the same convergence at every position.
- The light leaves with a convergence of -1.33 to -1.08 dioptres (1/m; negative: as from an object
  in front of the eye). One wrong radius would change that by much more, so it checks the whole
  table.
- Real rays through a pupil of 2 mm diameter leave within 0.26 dioptres of that.
- The patent's table does not say where the eye is; 15 mm behind the last surface is a choice. It
  changes the last digit of the values only.
- The table was read by a program and not by a person.
