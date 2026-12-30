# Zoom viewfinder, 0.33 to 0.94 times

- lens: US5513043A/table-1
- source: US5513043A
- example: Table 1 in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- half_field_deg: 33
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Asahi Kogaku Kogyo Kaisha from the patent "Real image type variable power
finder". It has 6 elements and 7 aspheric surfaces and shows the scene 0.33 to 0.94 times as large
as the bare eye sees it.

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
  of 3 mm for drawings.
- Half field: 33 degrees at the weakest magnification.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | half field (deg) | d2 | d4 | d8 |
|---|---|---|---|---|
| 1 | 33 | 1.5 | 18.3 | 14.1 |
| 2 | 19 | 5.33 | 9.03 | 19.54 |
| 3 | 11 | 1.5 | 3.6 | 28.8 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.5 | 1.49176 / 57.4 | plate or prism, drawn straight |
| 2 | infinity | d2 | air |  |
| 3 | -30.816 | 1.5 | 1.49176 / 57.4 | element 1, asphere |
| 4 | 9.13 | d4 | air | asphere |
| 5 | -13.205 | 1.4 | 1.58547 / 29.9 | element 2, asphere |
| 6 | -33 | 0.3 | air |  |
| 7 | 11 | 2.7 | 1.49176 / 57.4 | element 3 |
| 8 | -9 | d8 | air | asphere |
| 9 | -322.322 | 2.5 | 1.49176 / 57.4 | element 4, asphere |
| 10 | -22.525 | 3 | air | asphere |
| 11 | 19.975 | 2.5 | 1.49176 / 57.4 | element 5 |
| 12 | infinity | 3.8 | air |  |
| 13 | infinity | 23.5 | 1.49176 / 57.4 | plate or prism, drawn straight |
| 14 | infinity | 1.5 | air |  |
| 15 | 19.071 | 2.6 | 1.49176 / 57.4 | element 6, asphere |
| 16 | -24.7 | 1.5 | air |  |
| 17 | infinity | 1.2 | 1.49176 / 57.4 | plate or prism, drawn straight |
| 18 | infinity | 12 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -5.03E-04 | 3.947E-05 | -8.98E-07 | 7.55E-09 |
| 4 | 0 | -1E-03 | 5.62E-05 | -7.54E-07 | 0 |
| 5 | 0 | -6.8E-04 | 1.626E-05 | 4.84E-07 | 0 |
| 8 | 0 | 9.27E-05 | 1.667E-05 | -8.3E-08 | 0 |
| 9 | 0 | -6.28E-04 | -9.38E-06 | -7.972E-07 | 0 |
| 10 | 0 | -6.37E-04 | 5.353E-06 | -5.28E-07 | 0 |
| 15 | 0 | -6.903E-05 | 1.081E-07 | 1.025E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.33 |  | 0.0066 | printed | Table 1 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 0.55 |  | 0.0066 | printed | Table 1 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 0.94 |  | 0.0066 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.325, 0.553, 0.942 in the positions 1 to 3;
  the light reaches the eye with -0.94 to -0.69 diopters. The picture is upside down in the
  calculation (minus sign); the prism of the real finder turns it upright. For an object at 3 m it
  is -0.98, -0.98, -0.98 diopters.
- The patent prints -0.98 diopters at all positions. An object distance of 3 m, which is not
  printed, gives this value at all three positions; so the table is most likely made for that
  distance.
- The printed eye ring diameter is 3 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
