# Zoom viewfinder, 0.32 to 0.92 times

- lens: US5513043A/table-2
- source: US5513043A
- example: Table 2 in text.md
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
finder". It has 6 elements and 7 aspheric surfaces and shows the scene 0.32 to 0.92 times as large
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
| 1 | 33 | 1.5 | 18.3 | 12.1 |
| 2 | 19 | 5.39 | 8.85 | 17.66 |
| 3 | 11 | 1.5 | 3.3 | 27.1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.5 | 1.49176 / 57.4 | plate or prism, drawn straight |
| 2 | infinity | d2 | air |  |
| 3 | -20.66 | 1.5 | 1.49176 / 57.4 | element 1, asphere |
| 4 | 12.469 | d4 | air | asphere |
| 5 | 17.511 | 1.4 | 1.58547 / 29.9 | element 2, asphere |
| 6 | 12.931 | 0.3 | air |  |
| 7 | 14.164 | 2.7 | 1.49176 / 57.4 | element 3 |
| 8 | -9 | d8 | air | asphere |
| 9 | 13.725 | 2.5 | 1.49176 / 57.4 | element 4, asphere |
| 10 | 48.374 | 3.28 | air | asphere |
| 11 | 25.013 | 2.5 | 1.49176 / 57.4 | element 5 |
| 12 | infinity | 3.8 | air |  |
| 13 | infinity | 23.5 | 1.49176 / 57.4 | plate or prism, drawn straight |
| 14 | infinity | 1.5 | air |  |
| 15 | 22.057 | 2.6 | 1.49176 / 57.4 | element 6, asphere |
| 16 | -21.262 | 1.5 | air |  |
| 17 | infinity | 1.2 | 1.49176 / 57.4 | plate or prism, drawn straight |
| 18 | infinity | 12 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -5.3976E-05 | 2.8869E-05 | -8.2091E-07 | 7.506E-09 |
| 4 | 0 | -3.8315E-04 | 4.4426E-05 | -8.892E-07 | 0 |
| 5 | 0 | -6.6027E-04 | -5.6809E-06 | -3.9905E-07 | 0 |
| 8 | 0 | -2.9777E-04 | -4.1843E-06 | -3.3657E-07 | 0 |
| 9 | 0 | -7.35E-04 | -6.7139E-06 | 0 | 0 |
| 10 | 0 | -6.8329E-04 | -3.8434E-06 | 0 | 0 |
| 15 | 0 | -6.8074E-05 | 2.9471E-07 | -1.9712E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.32 |  | 0.0066 | printed | Table 2 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 0.54 |  | 0.0066 | printed | Table 2 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 0.92 |  | 0.0066 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.320, 0.544, 0.925 in the positions 1 to 3;
  the light reaches the eye with -0.96 to -0.71 diopters. The picture is upside down in the
  calculation (minus sign); the prism of the real finder turns it upright. For an object at 3 m it
  is -1.00, -0.99, -0.99 diopters.
- The patent prints -1 diopters at all positions. An object distance of 3 m, which is not printed,
  gives this value at all three positions; so the table is most likely made for that distance.
- The printed eye ring diameter is 3 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
