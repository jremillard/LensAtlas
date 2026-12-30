# Zoom viewfinder, embodiment 2, magnification 0.445 to 0.764

- lens: US6278544B1/embodiment-2
- source: US6278544B1
- example: Table 2, Embodiment 2, in text.md
- type: viewfinder
- elements: 9
- surfaces: sphere, even asphere
- materials: index and Abbe number
- configurations: 3
- object: infinity
- half_field_deg: 17.45 to 10.15
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder with a real picture for a camera by Asahi Kogaku. The prisms that turn the
picture upright are listed as plane blocks of plastic, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is
  the distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 23, the pupil of the eye.
- Aperture: not given. No expected value depends on it. Use a pupil of 2 mm at the eye for
  drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d6 | d10 |
|---|---|---|---|---|---|
| 1 | 0.445 | 17.45 | 1.5 | 18.92 | 17.92 |
| 2 | 0.605 | 12.9 | 4.86 | 10.99 | 22.49 |
| 3 | 0.764 | 10.15 | 4.92 | 6.42 | 27.01 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2.85 | 1.49176 / 57.4 | cover plate |
| 2 | infinity | d2 | air |  |
| 3 | 95.324 | 2.25 | 1.49176 / 57.4 | element 1 |
| 4 | 10.965 | 5.58 | air |  |
| 5 | -14.063 | 2.2 | 1.49176 / 57.4 | element 2 |
| 6 | -17.81 | d6 | air |  |
| 7 | 11.44 | 4.3 | 1.49176 / 57.4 | element 3 |
| 8 | -9.521 | 0.25 | air |  |
| 9 | -9.271 | 2.25 | 1.58547 / 29.9 | element 4 |
| 10 | -27.623 | d10 | air |  |
| 11 | 9.053 | 4.36 | 1.49176 / 57.4 | element 5 |
| 12 | 22.496 | 2.63 | air |  |
| 13 | -39.434 | 2.25 | 1.58547 / 29.9 | element 6 |
| 14 | infinity | 2.5 | air |  |
| 15 | infinity | 32.55 | 1.49176 / 57.4 | erecting prism, unfolded |
| 16 | infinity | 1.8 | air |  |
| 17 | 12.311 | 3.87 | 1.49176 / 57.4 | element 7 |
| 18 | 25.702 | 0.2 | air |  |
| 19 | 13.171 | 4.5 | 1.49176 / 57.4 | element 8 |
| 20 | -28.685 | 0.2 | air |  |
| 21 | 49.632 | 2.15 | 1.58547 / 29.9 | element 9 |
| 22 | 10.634 | 15.5 | air |  |
| 23 | infinity | 0 | air | stop, pupil of the eye |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | 4.485000E-05 | 0 |
| 4 | 0 | 1.862000E-05 | 0 |
| 7 | 0 | 5.429000E-05 | 0 |
| 10 | 0 | 1.777000E-04 | 0 |
| 12 | 0 | 2.970000E-04 | 0 |
| 19 | 0 | -1.628000E-04 | -8.920000E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| dioptre | convergence of the light behind the last surface | at the pupil of the eye, object at 3 m, every position | -1 | 1/m | 0.05 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no magnification. It prints -1.01, -1.00 and -1.01 dioptres; the table gives
  -0.98, -0.97 and -0.97 for an object 3 m away and -0.91, -0.85 and -0.78 for a far object.
- The distance of the eye from the last lens is printed as 15.5.
- The index behind surface 19 is printed "1.491.76" and taken as 1.49176, the plastic of the other
  lenses.
- The table was read by an AI from the text of the patent and traced before it was taken.
