# CD objective that corrects an astigmatic laser, anamorphic rear face

- lens: US5661607A/example
- source: US5661607A
- example: The single embodiment in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere, anamorphic asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.8481
- magnification: -0.1818181818
- wavelength_um: 0.78
- reading: AI

## Description

A single lens by Fuji Photo Optical that images a laser diode onto a CD, about 5.5 times smaller.
The rear face has slightly different curves in two directions, to cancel the astigmatism of the
laser.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are those at 780 nm, as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Anamorphic asphere: z = (cx x² + cy y²) / (1 + sqrt(1 - (1+Kx) cx² x² - (1+Ky) cy² y²)) + AR
  ((1-AP) x² + (1+AP) y²)² + BR ((1-BP) x² + (1+BP) y²)³ + CR ((1-CP) x² + (1+CP) y²)⁴ + DR ((1-DP)
  x² + (1+DP) y²)⁵.

## System

- Object at a distance of 1 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. For drawings use a numerical aperture of 0.45 at the disc (0.082
  at the object), as is usual for CD.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.3 | 1.519 | cover glass of the laser |
| 2 | infinity | 22.3055 | air |  |
| 3 | 2.818 | 3.05 | 1.537 | objective, asphere |
| 4 | y: -4.818, x: -4.823 | 2.3184 | air | anamorphic asphere |
| 5 | infinity | 1.2 | 1.55 | cover layer of the disc |
| 6 | infinity | -7.3e-06 | air |  |

Materials are the refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | 6.5339E-04 | -3.1614E-05 | -4.4542E-06 | -3.2805E-06 |

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 4 | -1 | -1 | 0.0084951 | -0.001204 | 3.993E-05 | 1.7635E-06 | 0.00061365 | 0.00051666 | 0.0010449 | 0.0003532 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -0.1818181818 | 1 | 0.000727 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The laser is astigmatic: its light seems to come from 24.1613 mm before the lens in the YZ plane
  and from 24.1908 mm in the XZ plane (both without the cover glass). The distances here are those
  of the YZ plane. The lens unites both in one point.
- The k of the patent is 0. It is 1 more than the usual conic constant, as in other patents of Fuji:
  with K = 0 the wave error is about 47 waves, with K = -1 below 0.002.
- The formula of the anamorphic asphere is only a picture in the patent. The usual one was taken
  (terms A_2 to A_5 are AR to DR, B_2 to B_5 are AP to DP); the signs were proved by tracing: with +
  for y and - for x the wave error is below 0.002 in both planes, the other way round it is 0.009
  and 0.007.
- The cover glass of 1.3 mm is part of the design; its place between laser and lens (here 1 mm from
  the laser) does not matter.
- The table was read by an AI from the text of the patent and traced before it was taken.
