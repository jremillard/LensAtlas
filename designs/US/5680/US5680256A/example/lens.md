# CD objective that corrects an astigmatic laser, anamorphic front face

- lens: US5680256A/example
- source: US5680256A
- example: The single embodiment in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere, anamorphic asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.8479
- magnification: -0.1818181818
- wavelength_um: 0.78
- reading: AI

## Description

A single lens by Fuji Photo Optical that images a laser diode onto a CD, about 5.5 times smaller.
The front face has slightly different curves in two directions, to cancel the astigmatism of the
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
| 2 | infinity | 22.3046 | air |  |
| 3 | y: 2.8178, x: 2.8185 | 3.05 | 1.537 | anamorphic asphere, objective |
| 4 | -4.818 | 2.3182 | air | asphere |
| 5 | infinity | 1.2 | 1.55 | cover layer of the disc |
| 6 | infinity | -3.86e-05 | air |  |

Materials are the refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -1 | 8.5011E-03 | -1.2041E-03 | 3.9917E-05 | 1.763E-06 |

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | -1 | -1 | 0.00065231 | -3.1503E-05 | -4.4491E-06 | -3.2798E-06 | -7.1454E-05 | -9.3336E-06 | -8.8169E-07 | -2.336E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -0.1818181818 | 1 | 0.000727 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The laser is astigmatic: its light seems to come from 24.1604 mm before the lens in the YZ plane
  and from 24.1899 mm in the XZ plane (both without the cover glass). The distances here are those
  of the YZ plane. The lens unites both in one point.
- The k of the patent is 0. It is 1 more than the usual conic constant, as in other patents of Fuji:
  with K = 0 the wave error is about 47 waves, with K = -1 below 0.002.
- The formula of the anamorphic asphere is only a picture in the patent. The usual one was taken
  (terms A_2 to A_5 are AR to DR, B_2 to B_5 are AP to DP).
- The cover glass of 1.3 mm is part of the design; its place between laser and lens (here 1 mm from
  the laser) does not matter.
- Misprint corrected: A_5 of the front face (DR) is -3.2798E-6; the patent text has -4.2798E-6. As
  printed the wave error is 0.14 waves, corrected 0.001. The sister patent US5661607A, with nearly
  the same lens, prints -3.2805E-6.
- The table was read by an AI from the text of the patent and traced before it was taken.
