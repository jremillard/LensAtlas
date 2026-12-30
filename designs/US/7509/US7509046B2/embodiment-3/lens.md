# Relay finder for a single-lens reflex camera, embodiment 3

- lens: US7509046B2/embodiment-3
- source: US7509046B2
- example: Numerical Embodiment 3, in text.md
- type: viewfinder
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

The finder of a reflex camera by Olympus, from the patent "Optical system, finder optical system,
relay type finder optical system, eyepiece optical system, and single-lens reflex". Instead of a
pentaprism, relay lenses carry the picture on the focusing screen to a second place, where the
eyepiece enlarges it; mirrors fold the way.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.56 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 7 from surface 1.
- Stop: surface 10.
- Aperture: not given in the text. Use a numerical aperture of 0.05 at the object for drawings.
- Field: not given in the text.
- Image: a virtual picture about 1 m in front of the eye at the first setting. The eye stands 23 mm
  behind the last surface.

| position | diopter | d24 | d29 |
|---|---|---|---|
| 1 | -1 | 7.79 | 3.38 |
| 2 | -3 | 5.58 | 5.59 |
| 3 | 1 | 9.96 | 1.2 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 10 | 1.51633 / 64.14 |  |
| 2 | infinity | 22.8 | 1.51633 / 64.14 |  |
| 3 | infinity | 10.8 | 1.51633 / 64.14 |  |
| 4 | -66.31 | 8.92 | air |  |
| 5 | infinity | 7.88 | air |  |
| 6 | 15.05 | 5.03 | 1.69350 / 53.21 | asphere |
| 7 | 191.03 | 0.46 | air |  |
| 8 | 14.6 | 4.84 | 1.80400 / 46.57 |  |
| 9 | 23.4 | 1.84 | air |  |
| 10 | infinity | 0.8 | air | aperture stop |
| 11 | -13.71 | 1.1 | 1.84666 / 23.78 |  |
| 12 | 9.89 | 8.96 | air |  |
| 13 | 1037.06 | 1.56 | 1.71736 / 29.52 |  |
| 14 | 24.71 | 5.59 | 1.80400 / 46.57 |  |
| 15 | -20.86 | 10.41 | air |  |
| 16 | infinity | 11.73 | air |  |
| 17 | 26.73 | 5.36 | 1.52542 / 55.78 | asphere |
| 18 | -273.06 | 10.41 | air | asphere |
| 19 | infinity | 10.82 | air |  |
| 20 | 59.97 | 2.97 | 1.52542 / 55.78 | asphere |
| 21 | infinity | 0 | air |  |
| 22 | infinity | 4.14 | air | second picture |
| 23 | infinity | 1 | 1.51633 / 64.14 |  |
| 24 | infinity | d24 | air |  |
| 25 | -14.54 | 1.37 | 1.84666 / 23.78 |  |
| 26 | 69.47 | 6.36 | 1.60311 / 60.64 |  |
| 27 | -20.03 | 0.5 | air |  |
| 28 | 284.63 | 3.67 | 1.78590 / 44.20 |  |
| 29 | -38.06 | d29 | air |  |
| 30 | 37.41 | 3.3 | 1.83400 / 37.16 |  |
| 31 | infinity | -980.5425 | air |  |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 6 | 0.059 | 1.2E-05 |
| 17 | -0.8962 | 1.73E-05 |
| 18 | -0.0551 | 1.6E-05 |
| 20 | -0.255 | 6.3E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| diopter_1 | vergence of the light at the eye, 1000 divided by the distance of the virtual picture from the pupil in mm | position 1 | -1 | diopter | 0.05 | printed | table |
| diopter_2 | vergence of the light at the eye, 1000 divided by the distance of the virtual picture from the pupil in mm | position 2 | -3 | diopter | 0.05 | printed | table |
| diopter_3 | vergence of the light at the eye, 1000 divided by the distance of the virtual picture from the pupil in mm | position 3 | 1 | diopter | 0.05 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- At the three settings the light reaches the eye with -1.00, -3.00 and +1.00 diopters, as printed
  (-1, -3 and +1).
- The numbers of the surfaces are one less than in the patent, which counts the focusing screen as
  r_1. The mirrors are unfolded.
- The table was read by an AI from the text of the patent and traced before it was taken.
