# Zoom viewfinder, 0.48 to 0.83 times

- lens: US5471271A/embodiment-4-panoramic
- source: US5471271A
- example: Embodiment 4-panoramic in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- half_field_deg: 23.15
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Olympus Optical Co., Ltd. from the patent "Real image mode variable
magnification finder optical system". It has 5 elements and 4 aspheric surfaces and shows the scene
0.48 to 0.83 times as large as the bare eye sees it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3000 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 mm for drawings.
- Half field: 23.15 degrees at the weakest magnification.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|
| 1 | 23.15 | 6.6724 | 7.3994 | 1 |
| 2 | 17.35 | 3.8594 | 5.2024 | 6.01 |
| 3 | 13.25 | 3.1924 | 1 | 10.8795 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -779.4136 | 1.5 | 1.58423 / 30.49 | element 1 |
| 2 | 10.3355 | d2 | air | asphere |
| 3 | 6.3076 | 3.038 | 1.49241 / 57.66 | element 2, asphere |
| 4 | 8.2961 | d4 | air |  |
| 5 | 20.8296 | 2.376 | 1.49241 / 57.66 | element 3 |
| 6 | -15.9006 | d6 | air | asphere |
| 7 | 15.1399 | 21 | 1.49241 / 57.66 | element 4 |
| 8 | infinity | 1 | air |  |
| 9 | infinity | 23.5 | 1.49241 / 57.66 | plate or prism, drawn straight |
| 10 | infinity | 2.82 | air |  |
| 11 | 22.0057 | 3.2 | 1.49241 / 57.66 | element 5 |
| 12 | -18.5419 | 20 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | 3.2742E-06 | 2.9354E-06 | 1.6774E-07 |
| 3 | 0 | -5.1418E-04 | 3.0992E-08 | -3.7232E-07 |
| 6 | 0 | 1.3005E-04 | -6.2158E-07 | 1.9779E-08 |
| 12 | 0 | 7.4822E-05 | -5.0612E-07 | 5.4551E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.48 |  | 0.006 | printed | Embodiment 4-panoramic in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 0.64 |  | 0.0064 | printed | Embodiment 4-panoramic in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 0.83 |  | 0.0083 | printed | Embodiment 4-panoramic in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.477, 0.633, 0.824 in the positions 1 to 3;
  the light reaches the eye with -0.35 to -0.13 diopters. The picture is upside down in the
  calculation (minus sign); the prism of the real finder turns it upright. For an object at 3 m it
  is -0.43, -0.40, -0.35 diopters.
- The patent prints P = 1 + K. The table is the one for panoramic photography. The prisms are drawn
  straight.
- The object distance is not printed. With 3 m, as in the lenses of embodiments 1 and 2 here, the
  light leaves about equally converging at every magnification.
- Surface 6: the patent prints A4 = -1.3005e-4 here, but +1.3005e-4 for the same lens in the
  ordinary table. Rays through the pupil of the eye prove the plus sign: the edge of the field is
  then several times as sharp.
- Surface 6: A8 is printed as +1.9779e-8 here and -1.9779e-8 in the ordinary table. Both are kept as
  printed; the difference is too small to see in the rays.
- The table was read by an AI from the text of the patent and traced before it was taken.
