# Zoom viewfinder, 0.32 to 0.92 times

- lens: US5513043A/table-4
- source: US5513043A
- example: Table 4 in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- half_field_deg: 33
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Asahi Kogaku Kogyo Kaisha from the patent "Real image type variable power
finder". It has 5 elements and 7 aspheric surfaces and shows the scene 0.32 to 0.92 times as large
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
| 1 | 33 | 1.5 | 18.3 | 16.37 |
| 2 | 17 | 6.68 | 7.29 | 22.2 |
| 3 | 11 | 4.36 | 3 | 28.8 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.5 | 1.49176 / 57.4 | plate or prism, drawn straight |
| 2 | infinity | d2 | air |  |
| 3 | -27.251 | 1.5 | 1.49176 / 57.4 | element 1, asphere |
| 4 | 10.085 | d4 | air | asphere |
| 5 | 286.788 | 1.4 | 1.58547 / 29.9 | element 2, asphere |
| 6 | 29.238 | 0.3 | air |  |
| 7 | 10.259 | 2.7 | 1.49176 / 57.4 | element 3, asphere |
| 8 | -9.182 | d8 | air | asphere |
| 9 | 7.659 | 2.5 | 1.49176 / 57.4 | element 4, asphere |
| 10 | infinity | 3.8 | air |  |
| 11 | infinity | 23.5 | 1.49176 / 57.4 | plate or prism, drawn straight |
| 12 | infinity | 1.5 | air |  |
| 13 | 15.519 | 2.6 | 1.49176 / 57.4 | element 5, asphere |
| 14 | -34.217 | 1.5 | air |  |
| 15 | infinity | 1.2 | 1.49176 / 57.4 | plate or prism, drawn straight |
| 16 | infinity | 12 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -8.6855E-04 | 7.8515E-05 | -2.3317E-06 | 2.4057E-08 |
| 4 | 0 | -1.3256E-03 | 9.6103E-05 | -2.2456E-06 | 0 |
| 5 | 0 | -3.1794E-04 | -1.7211E-06 | 0 | 0 |
| 7 | 0 | -3.7141E-04 | 1.748E-08 | 0 | 0 |
| 8 | 0 | -4.5817E-05 | -1.2539E-06 | 0 | 0 |
| 9 | 0 | -1.9389E-03 | 2.5097E-05 | 0 | 0 |
| 13 | 0 | -8.5263E-05 | -1.0763E-07 | 1.5393E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.32 |  | 0.0066 | printed | Table 4 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 0.6 |  | 0.0066 | printed | Table 4 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 0.92 |  | 0.0066 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.317, 0.600, 0.921 in the positions 1 to 3;
  the light reaches the eye with -0.97 to -0.72 diopters. The picture is upside down in the
  calculation (minus sign); the prism of the real finder turns it upright. For an object at 3 m it
  is -1.00, -1.01, -1.00 diopters.
- The patent prints -1 diopters at all positions. An object distance of 3 m, which is not printed,
  gives this value at all three positions; so the table is most likely made for that distance.
- The printed eye ring diameter is 3 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
