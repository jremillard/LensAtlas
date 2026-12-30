# Endoscope with throw-away plastic relays, with eyepiece, 70 degrees

- lens: US5852511A/embodiment-1
- source: US5852511A
- example: First embodiment, in text.md
- type: endoscope objective
- elements: 23
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: finite
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: AI

## Description

A complete stiff endoscope by Olympus whose front part is thrown away after one use. The part inside
the body has only single plastic lenses, all of the same plastic, and its color error is left as it
is. The eyepiece, which stays with the doctor, has the opposite color error. From the patent
"Optical system for non-flexible endoscopes".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 35 from surface 1.
- Stop: surface 6.
- Numerical aperture at the object 0.0076.
- Half field: 35 degrees.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.7 | 1.52566 / 56.28 |  |
| 2 | 1.5912 | 3.19 | air | asphere |
| 3 | -11.785 | 4.9 | 1.52566 / 56.28 |  |
| 4 | -11.0852 | 34.85 | air | asphere |
| 5 | 24.6414 | 8.8741 | 1.52566 / 56.28 | asphere |
| 6 | infinity | 10.6659 | 1.52566 / 56.28 | stop, inside the lens |
| 7 | -24.6414 | 38.79 | air | asphere |
| 8 | 24.6414 | 19.54 | 1.52566 / 56.28 | asphere |
| 9 | -24.6414 | 39.46 | air | asphere |
| 10 | 24.6414 | 19.54 | 1.52566 / 56.28 | asphere |
| 11 | -24.6414 | 39.46 | air | asphere |
| 12 | 24.6414 | 19.54 | 1.52566 / 56.28 | asphere |
| 13 | -24.6414 | 39.46 | air | asphere |
| 14 | 24.6414 | 19.54 | 1.52566 / 56.28 | asphere |
| 15 | -24.6414 | 39.46 | air | asphere |
| 16 | 24.6414 | 19.54 | 1.52566 / 56.28 | asphere |
| 17 | -24.6414 | 15 | air | asphere |
| 18 | infinity | 1 | 1.51633 / 64.15 |  |
| 19 | infinity | 3.54 | air |  |
| 20 | 26.37 | 2.5 | 1.77250 / 49.60 |  |
| 21 | -8.637 | 1 | 1.84666 / 23.78 |  |
| 22 | -90.935 | 0.5 | air |  |
| 23 | 26.37 | 2.5 | 1.77250 / 49.60 |  |
| 24 | -8.637 | 1 | 1.84666 / 23.78 |  |
| 25 | -90.935 | 7.95 | air |  |
| 26 | infinity | 2 | 1.77250 / 49.60 |  |
| 27 | -5.352 | 1 | 1.78472 / 25.71 |  |
| 28 | infinity | 0.03 | air |  |
| 29 | infinity | 2 | 1.77250 / 49.60 |  |
| 30 | -5.352 | 1 | 1.78472 / 25.71 |  |
| 31 | infinity | 14.61 | air |  |
| 32 | 9.034 | 3.8 | 1.77250 / 49.60 |  |
| 33 | -6.483 | 1 | 1.84666 / 23.78 |  |
| 34 | 24.055 | 6.98 | air |  |
| 35 | infinity | 13.37 | air | field stop, intermediate picture |
| 36 | 19.706 | 3.5 | 1.69680 / 55.53 |  |
| 37 | -7.825 | 1 | 1.80610 / 40.95 |  |
| 38 | -17.401 | 4.04 | air |  |
| 39 | infinity | 1 | 1.51633 / 64.15 |  |
| 40 | infinity | -1034.214 | air |  |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 2 | -0.8146 |
| 4 | 5.9508 |
| 5 | -2.3156 |
| 7 | -2.3156 |
| 8 | -2.3156 |
| 9 | -2.3156 |
| 10 | -2.3156 |
| 11 | -2.3156 |
| 12 | -2.3156 |
| 13 | -2.3156 |
| 14 | -2.3156 |
| 15 | -2.3156 |
| 16 | -2.3156 |
| 17 | -2.3156 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| dioptre | convergence of the light behind the last surface | at the pupil of the eye | -1 | 1/m | 0.05 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the table prints n9 = 4.52566. All lenses of this part have 1.52566, and embodiment 2
  prints it.
- The printed image height, 1.48, belongs to the picture inside the eyepiece, near surface 35.
- The numerical aperture of the light at the object is printed.
- The first 17 surfaces are the throw-away part and are the same in embodiments 1 and 2.
- The table was read by an AI from the text of the patent and traced before it was taken.
