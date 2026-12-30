# Zoom viewfinder, 0.5 to 0.92 times

- lens: US5471271A/embodiment-3-panoramic
- source: US5471271A
- example: Embodiment 3-panoramic in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- half_field_deg: 23.55
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Olympus Optical Co., Ltd. from the patent "Real image mode variable
magnification finder optical system". It has 5 elements and 4 aspheric surfaces and shows the scene
0.5 to 0.92 times as large as the bare eye sees it.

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
- Half field: 23.55 degrees at the weakest magnification.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | half field (deg) | d2 | d4 |
|---|---|---|---|
| 1 | 23.55 | 9.5484 | 3.3592 |
| 2 | 17.1 | 5.0864 | 5.2739 |
| 3 | 12.15 | 1.2708 | 8.2714 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -14.0362 | 1 | 1.58423 / 30.49 | element 1 |
| 2 | 38.1505 | d2 | air | asphere |
| 3 | 7.8093 | 4.5 | 1.49241 / 57.66 | element 2 |
| 4 | -11.9982 | d4 | air | asphere |
| 5 | -187.675 | 18 | 1.58423 / 30.49 | element 3, asphere |
| 6 | infinity | 1 | air |  |
| 7 | 16.5801 | 22 | 1.49241 / 57.66 | element 4 |
| 8 | infinity | 4.719 | air |  |
| 9 | 21.6436 | 3 | 1.49241 / 57.66 | element 5, asphere |
| 10 | -20.3063 | 20 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -3.993E-05 | -1.191E-05 | 1.785E-06 |
| 4 | 0 | 6.7757E-04 | 4.4342E-06 | 6.8511E-08 |
| 5 | 0 | -2.103E-04 | 1.2608E-05 | -6.5852E-07 |
| 9 | 0 | -8.19E-05 | 4.4497E-07 | -2.3788E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.5 |  | 0.006 | printed | Embodiment 3-panoramic in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 0.68 |  | 0.0068 | printed | Embodiment 3-panoramic in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 0.92 |  | 0.0092 | printed | Embodiment 3-panoramic in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.484, 0.640, 0.884 in the positions 1 to 3;
  the light reaches the eye with -0.40 to -0.20 diopters. The picture is upside down in the
  calculation (minus sign); the prism of the real finder turns it upright. For an object at 3 m it
  is -0.47, -0.47, -0.46 diopters.
- The patent prints P = 1 + K. The table is the one for panoramic photography. The prisms are drawn
  straight.
- The object distance is not printed. With 3 m, as in the lenses of embodiments 1 and 2 here, the
  light leaves about equally converging at every magnification.
- Surface 9: A6 is +4.4497e-7 here; the table for ordinary photography prints a minus sign for the
  same lens, which rays disprove.
- The table was read by an AI from the text of the patent and traced before it was taken.
