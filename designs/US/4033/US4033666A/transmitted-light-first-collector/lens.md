# US4033666A: zoom illuminator for transmitted light, first collector

- lens: US4033666A/transmitted-light-first-collector
- source: US4033666A
- example: Table II, in text.md
- type: microscope illuminator
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A collector of two lenses (one aspheric surface) and two movable plano-convex lenses fill the
field iris and the back opening of the microscope condenser with light. Moving the pair of lenses
adapts the light to objectives from 4x to 100x. Two fixed lens groups behind the iris throw the
picture of the lamp filament onto the back opening of the condenser.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 6.25 from surface 1.
- Stop: not given in the text. Use surface 3. No expected value depends on it.
- Numerical aperture at the object 0.5. The patent does not print one.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | S3 | S5 |
|---|---|---|
| 1 | 14.75 | 56.25 |
| 2 | 29.75 | 41.25 |
| 3 | 53.75 | 17.25 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -32.717 | 4.5 | 1.523 / 58.60 |  |
| 2 | -8 | 0.25 | air |  |
| 3 | 21.603 | 6 | 1.523 / 58.60 |  |
| 4 | -9.6065 | S3 | air | asphere |
| 5 | 13.48 | 4 | 1.523 / 58.60 |  |
| 6 | infinity | 7 | air |  |
| 7 | infinity | 4 | 1.523 / 58.60 |  |
| 8 | -16 | S5 | air |  |
| 9 | infinity | 10 | air | field iris |
| 10 | 105.05 | 7.5 | 1.786 / 25.52 |  |
| 11 | 38.25 | 20 | 1.588 / 61.19 |  |
| 12 | -48.5 | 52 | air |  |
| 13 | 49.75 | 12 | 1.498 / 66.94 |  |
| 14 | -240.07 | 65 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -1 | 0.000181924 | -3.61616E-06 | 9.43675E-08 | -7.43223E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_1 | distance of the filament image behind surface 14 | position 1 (4x objective) | 65 | mm | 3 | printed | table, S8 |
| image_2 | distance of the filament image behind surface 14 | position 2 (10x objective) | 65 | mm | 4 | printed | table, S8 |
| magnification_collector | magnification of the collector, surfaces 1 to 4 | filament 6.25 mm in front of surface 1 | 3 |  | 0.03 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Position 1 is for 4x, 2 for 10x and 3 for 100x objectives. The table puts the paraxial filament
  image 66.4 mm behind the last surface in position 1 and 68.3 mm in position 2; the patent prints
  65. In position 3 the filament is not imaged at the condenser: the paraxial image is 220 mm in
  front of the last surface. The patent says nothing about this.
- This is the version with the first collector (FIG. 2, Table II). The one with the second collector
  (FIG. 3, Table IV) is [transmitted-light](../transmitted-light/lens.md).
- Misprint: the radius of surface 1 is printed as 32.717, without its minus sign. Table I prints
  -3.38335 times the focal length of the condenser, 9.67 mm, which is -32.717, and the text calls
  this lens concavo-convex. With the minus sign the collector magnifies 3.03 times, close to the
  printed 3; as printed it would be 2.43.
- Misprint: the conic constant of surface 4 is printed as k = 1.0, for a formula with (k + 1). With
  +1 the light of a point on the filament misses its image behind the collector by 0.74 mm at a
  numerical aperture of 0.3; with -1 it is 0.06 mm. US4027944A of the same maker has the same
  misprint: 1 in the description, -1 in the claim.
- Misprint: surface 4, the last term is printed as +0.743223 x 10^-9. It is taken with a minus sign,
  as this term has in the second collector. At a numerical aperture of 0.5 the light then misses the
  image by 0.23 mm instead of 1.66 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
