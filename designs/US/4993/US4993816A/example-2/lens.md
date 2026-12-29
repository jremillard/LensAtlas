# Projection television lens, 6 lenses, F/0.99, f = 82.429 mm

- lens: US4993816A/example-2
- source: US4993816A
- example: example 2, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 82.429
- f_number: 0.99
- magnification: -0.0961
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for a projection television, by Pioneer. It throws the picture of a small, very bright
picture tube onto a large screen; a set has three of them, for red, green and blue. Glass lenses
carry most of the power. Two of the six lenses are thin plastic shells with aspheric surfaces. The
table runs from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 977.49 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 115.87 | 9.74 | 1.638 / 55.5 |  |
| 2 | 297.3 | 7.33 | air |  |
| 3 | 63.75 | 8.02 | 1.492 / 61.3 | asphere |
| 4 | 114.42 | 6.83 | air | asphere |
| 5 | 246.97 | 3 | 1.728 / 28.3 |  |
| 6 | 72.66 | 9.73 | air |  |
| 7 | 83.66 | 17.76 | 1.589 / 61.3 |  |
| 8 | -117.84 | 17.07 | air |  |
| 9 | -775.71 | 9.41 | 1.517 / 64.2 |  |
| 10 | -86.44 | 32.84 | air |  |
| 11 | -29.94 | 3.2 | 1.491 / 58.2 | asphere |
| 12 | -35.5 | 5 | 1.438 / 63.8 | cooling liquid, asphere |
| 13 | infinity | 10.3 | 1.542 / 55.5 | tube glass |
| 14 | infinity | 0 | air | inside of the tube, with the phosphor |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -9.811E-07 | 6.449E-10 | -2.587E-12 | 8.615E-16 |
| 4 | 0 | 1.696E-07 | -7.44E-11 | -1.793E-12 | 7.065E-16 |
| 11 | -1 | -1.711E-07 | -2.031E-09 | 1.448E-12 | -7.534E-16 |
| 12 | -0.5 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 82.429 | mm | 0.33 | printed | example 2 in text.md |
| magnification | magnification |  | -0.0961 |  | 0.000384 | printed | example 2 in text.md |
| bf | paraxial image, from the phosphor (last surface) |  | 0 | mm | 0.97 | printed | example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The exponent of the r^6 term of surface 3 is cut off in the text. It is -9, as the ray trace
  shows.
- The distance of the screen is not printed. It is calculated from the printed magnification.
- The paraxial image lies 0.74 mm behind the phosphor.
- The table was read by an AI from the text of the patent and traced before it was taken.
