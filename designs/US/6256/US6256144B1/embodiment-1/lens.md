# Zoom viewfinder, angular magnification 0.43 to 1

- lens: US6256144B1/embodiment-1
- source: US6256144B1
- example: Embodiment 1, in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.43 to 1 times as large as without
it. The patent's title is "Real image mode variable magnification finder". Prisms are listed as
plane blocks of glass, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3000 from surface 1.
- Stop: surface 12.
- Aperture: 4 mm diameter at the stop.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|---|
| 1 | 0.43 | 26 | 6.15 | 1.844 | 1.716 |
| 2 | 0.64 | 17.1 | 3.482 | 0.924 | 4.19 |
| 3 | 1 | 10.8 | 1.231 | 0.2 | 8.278 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -22.013 | 0.8 | 1.58423 / 30.49 |  |
| 2 | 12.273 | d2 | air | asphere |
| 3 | -3.597 | 1.147 | 1.58423 / 30.49 | asphere |
| 4 | -9.743 | d4 | air |  |
| 5 | 7.775 | 2.043 | 1.52542 / 55.78 | asphere |
| 6 | -4.613 | d6 | air | asphere |
| 7 | -17.007 | 23.9 | 1.52542 / 55.78 |  |
| 8 | -14.423 | 0 | air |  |
| 9 | infinity | 18 | air |  |
| 10 | 28.036 | 2.6 | 1.49241 / 57.66 |  |
| 11 | -14.005 | 18.5 | air | asphere |
| 12 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.02222 | -2.89549E-04 | -5.06179E-05 | 3.39356E-06 | 0 |
| 3 | -1.19309 | -2.50359E-03 | -3.43509E-04 | 2.66297E-05 | -3.31788E-06 |
| 5 | -13.22244 | 9.85901E-04 | -6.07753E-05 | -1.42148E-06 | 5.49069E-08 |
| 6 | -0.28412 | 5.47072E-04 | 6.94534E-05 | -4.73049E-06 | 0 |
| 11 | -3.60103 | -4.8688E-05 | -2.05766E-06 | 1.08973E-07 | -1.73226E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.43 |  | 0.0055 | printed | head of the table |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.64 |  | 0.0055 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 1 |  | 0.55 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.47 to -0.46 dioptres (1/m; negative: as from an object
  in front of the eye). One wrong radius would change that by much more, so it checks the whole
  table.
- Real rays through a pupil of 2 mm diameter leave within 0.29 dioptres of that.
- Object: The distance of the object is not printed. 3000 mm is taken because the light then leaves
  with nearly the same convergence at every position.
- The table was read by a program and not by a person.
