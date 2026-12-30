# Relay finder for a single-lens reflex camera, embodiment 1

- lens: US7509046B2/embodiment-1
- source: US7509046B2
- example: Numerical Embodiment 1, in text.md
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
| 1 | -1 | 7.68 | 3.36 |
| 2 | -3 | 5.5 | 5.54 |
| 3 | 1 | 9.84 | 1.2 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 10 | 1.51633 / 64.14 |  |
| 2 | infinity | 22.8 | 1.51633 / 64.14 | mirror face, unfolded |
| 3 | infinity | 10.8 | 1.51633 / 64.14 | mirror face, unfolded |
| 4 | infinity | 8.92 | air |  |
| 5 | infinity | 7.88 | air | mirror face, unfolded |
| 6 | 14.94 | 4.72 | 1.69350 / 53.21 | asphere |
| 7 | 200.43 | 0.44 | air |  |
| 8 | 14.06 | 4.81 | 1.80400 / 46.57 |  |
| 9 | 25.38 | 2.09 | air |  |
| 10 | infinity | 0.75 | air | aperture stop |
| 11 | -14.5 | 1.1 | 1.84666 / 23.78 |  |
| 12 | 10.42 | 8.92 | air |  |
| 13 | 300.05 | 1.6 | 1.71736 / 29.52 |  |
| 14 | 26.5 | 5.46 | 1.80400 / 46.57 |  |
| 15 | -22.88 | 10.71 | air |  |
| 16 | infinity | 11.22 | air | mirror face, unfolded |
| 17 | 30.04 | 5.55 | 1.52542 / 55.78 | asphere |
| 18 | -276.45 | 10.67 | air | asphere |
| 19 | infinity | 11 | air | mirror face, unfolded |
| 20 | 56.07 | 3.05 | 1.52542 / 55.78 | asphere |
| 21 | infinity | 0 | air |  |
| 22 | infinity | 4.14 | air | second picture |
| 23 | infinity | 1 | 1.51633 / 64.14 |  |
| 24 | infinity | d24 | air |  |
| 25 | -14.71 | 1.37 | 1.84666 / 23.78 |  |
| 26 | 66.77 | 6.56 | 1.60311 / 60.64 |  |
| 27 | -20 | 0.5 | air |  |
| 28 | 244.69 | 3.62 | 1.78590 / 44.20 |  |
| 29 | -39.79 | d29 | air |  |
| 30 | 37.55 | 3.3 | 1.83400 / 37.16 |  |
| 31 | infinity | -986.8647 | air |  |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 6 | 0.1155 | 6.48E-06 |
| 17 | -0.8404 | 1.39E-05 |
| 18 | 84.0521 | 1.29E-05 |
| 20 | -0.6627 | 3.05E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fA | focal length of the eyepiece (surfaces 25 to 31) at -1 diopter |  | 26.66 | mm | 0.05 | printed | condition values f_A |
| diopter_1 | vergence of the light at the eye, 1000 divided by the distance of the virtual picture from the pupil in mm | position 1 | -1 | diopter | 0.05 | printed | table |
| diopter_2 | vergence of the light at the eye, 1000 divided by the distance of the virtual picture from the pupil in mm | position 2 | -3 | diopter | 0.05 | printed | table |
| diopter_3 | vergence of the light at the eye, 1000 divided by the distance of the virtual picture from the pupil in mm | position 3 | 1 | diopter | 0.05 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the radius r_19 is printed 276.45 and taken as -276.45, as Numerical
  Embodiment 0 has it. With it the picture is seen at -0.99, -2.99 and +1.02 diopters at the three
  settings, printed are -1, -3 and +1; as printed it would be -4.3, -6.3 and -2.2.
- At the three settings the light reaches the eye with -0.99, -2.99 and +1.02 diopters, as printed
  (-1, -3 and +1).
- The numbers of the surfaces are one less than in the patent, which counts the focusing screen as
  r_1. The mirrors are unfolded.
- Numerical Embodiment 0 of the patent is the same finder with rounded numbers and is left out.
- The table was read by an AI from the text of the patent and traced before it was taken.
