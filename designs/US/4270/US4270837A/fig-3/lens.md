# Periscope viewfinder, 8 elements, life size

- lens: US4270837A/fig-3
- source: US4270837A
- example: table for FIG. 3, in text.md
- type: viewfinder
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A periscope finder for an instant camera, by Polaroid. It is a long thin tube of relay lenses: the
scene is imaged three times on its way, so that the eye sees it upright, at its natural size, beside
a frame in the tube. Eight small lenses, half of them molded from acrylic plastic with aspheric
faces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.46098 | 3.048 | 1.4917 / 57.2 | asphere |
| 2 | -15.46098 | 30.8102 | air | asphere |
| 3 | 15.46098 | 3.048 | 1.4917 / 57.2 | asphere |
| 4 | -15.46098 | 0.0508 | air | asphere |
| 5 | -15.46098 | 0.762 | 1.5168 / 64.2 |  |
| 6 | 70.02272 | 46.12894 | air |  |
| 7 | -52.64912 | 2.54 | 1.5168 / 64.2 |  |
| 8 | -34.30778 | 0.254 | air |  |
| 9 | 31.16326 | 2.54 | 1.5168 / 64.2 |  |
| 10 | -320.49212 | 63.26886 | air |  |
| 11 | -22.02434 | 0.762 | 1.5168 / 64.2 |  |
| 12 | 67.183 | 0.0508 | air |  |
| 13 | 20.4978 | 3.048 | 1.4917 / 57.2 | asphere |
| 14 | -20.4978 | 39.00424 | air | asphere |
| 15 | 20.4978 | 3.048 | 1.4917 / 57.2 | asphere |
| 16 | -20.4978 | 15.24 | air | asphere |
| 17 | infinity | -385.4023 | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 1 | 0 | -6.102374E-05 |
| 2 | 0 | 6.102374E-05 |
| 3 | 0 | -6.102374E-05 |
| 4 | 0 | 6.102374E-05 |
| 13 | 0 | -2.471462E-05 |
| 14 | 0 | 2.471462E-05 |
| 15 | 0 | -2.471462E-05 |
| 16 | 0 | 2.471462E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification, absolute value | small angles, seen from the pupil of the eye | 1 |  | 0.03 | printed | "unit optical power" in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints no unit. Inches are taken and turned into mm (1 inch = 25.4 mm): then the finder
  is 200 mm long.
- The formula of the aspheric term A is only a picture in the text. It is read as z = sphere + A
  H^4, with the sign of A turned at faces that curve the other way: with that the light at 5 to 15
  degrees leaves with the same -2 dioptres as in the middle. Without it, it would be tens of
  dioptres off.
- The distance of the eye, 0.6 inches, is not printed. The picture is evenly sharp for an eye at
  that place.
- The calculated magnification is 0.97.
- The mirrors that fold the tube are not in the table and are left out.
- The table was read by an AI from the text of the patent and traced before it was taken.
