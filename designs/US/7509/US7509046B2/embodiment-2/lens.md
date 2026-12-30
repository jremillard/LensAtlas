# Relay finder for a single-lens reflex camera, embodiment 2

- lens: US7509046B2/embodiment-2
- source: US7509046B2
- example: Numerical Embodiment 2, in text.md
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
| 1 | -1 | 7.66 | 3.31 |
| 2 | -3 | 5.48 | 5.49 |
| 3 | 1 | 9.81 | 1.16 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 10 | 1.51633 / 64.14 |  |
| 2 | infinity | 22.8 | 1.51633 / 64.14 | mirror face, unfolded |
| 3 | infinity | 10.8 | 1.51633 / 64.14 | mirror face, unfolded |
| 4 | infinity | 8.92 | air |  |
| 5 | infinity | 7.88 | air | mirror face, unfolded |
| 6 | 14.32 | 4.64 | 1.71300 / 53.87 |  |
| 7 | 484.25 | 0.41 | air |  |
| 8 | 15.5 | 4.78 | 1.80400 / 46.57 |  |
| 9 | 23.2 | 2.07 | air |  |
| 10 | infinity | 0.75 | air | aperture stop |
| 11 | -15.23 | 1.33 | 1.84666 / 23.78 |  |
| 12 | 10.3 | 8.86 | air |  |
| 13 | 312.27 | 1.49 | 1.71736 / 29.52 |  |
| 14 | 27.57 | 5.55 | 1.80400 / 46.57 |  |
| 15 | -22.16 | 10.71 | air |  |
| 16 | infinity | 11.24 | air | mirror face, unfolded |
| 17 | 31.04 | 5.53 | 1.52542 / 55.78 | asphere |
| 18 | -291.42 | 10.67 | air | asphere |
| 19 | infinity | 11 | air | mirror face, unfolded |
| 20 | 52.58 | 3.05 | 1.49236 / 57.86 | asphere |
| 21 | infinity | 0 | air |  |
| 22 | infinity | 4.14 | air | second picture |
| 23 | infinity | 1 | 1.51633 / 64.14 |  |
| 24 | infinity | d24 | air |  |
| 25 | -14.33 | 1.34 | 1.84666 / 23.78 |  |
| 26 | 75.22 | 6.54 | 1.60311 / 60.64 |  |
| 27 | -20.34 | 0.5 | air |  |
| 28 | 238.56 | 3.8 | 1.78590 / 44.20 |  |
| 29 | -37.8 | d29 | air |  |
| 30 | 40.09 | 3.23 | 1.83400 / 37.16 |  |
| 31 | -797.23 | -947.7228 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 17 | -0.8405 | 1.73E-05 | 0 |
| 18 | 84.0517 | 1.64E-05 | 0 |
| 20 | -0.6627 | 4.5E-05 | -1.81E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fA | focal length of the eyepiece (surfaces 25 to 31) at -1 diopter |  | 26.82 | mm | 0.05 | printed | condition values f_A |
| diopter_1 | vergence of the light at the eye, 1000 divided by the distance of the virtual picture from the pupil in mm | position 1 | -1 | diopter | 0.05 | printed | table |
| diopter_2 | vergence of the light at the eye, 1000 divided by the distance of the virtual picture from the pupil in mm | position 2 | -3 | diopter | 0.05 | printed | table |
| diopter_3 | vergence of the light at the eye, 1000 divided by the distance of the virtual picture from the pupil in mm | position 3 | 1 | diopter | 0.05 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- At the three settings the light reaches the eye with -1.03, -3.03 and +0.97 diopters, as printed
  (-1, -3 and +1).
- The numbers of the surfaces are one less than in the patent, which counts the focusing screen as
  r_1. The mirrors are unfolded.
- The table was read by an AI from the text of the patent and traced before it was taken.
