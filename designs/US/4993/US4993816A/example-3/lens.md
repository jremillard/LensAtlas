# Projection television lens, 6 lenses, F/0.99, f = 82.433 mm

- lens: US4993816A/example-3
- source: US4993816A
- example: example 3, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 82.433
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

- Object at a distance of 980.77 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 86.07 | 17.01 | 1.639 / 55.5 |  |
| 2 | 547.76 | 2.31 | air |  |
| 3 | 62.26 | 8.24 | 1.492 / 61.3 | asphere |
| 4 | 106.7 | 4.13 | air | asphere |
| 5 | 302.46 | 3 | 1.728 / 28.3 |  |
| 6 | 60.51 | 12.64 | air |  |
| 7 | 87.21 | 19.03 | 1.589 / 61.3 |  |
| 8 | -91.57 | 11.65 | air |  |
| 9 | -134.1 | 8.97 | 1.517 / 64.2 |  |
| 10 | -67.43 | 30.77 | air |  |
| 11 | -29.94 | 3.2 | 1.491 / 58.2 | asphere |
| 12 | -35.5 | 5 | 1.438 / 63.8 | cooling liquid, asphere |
| 13 | infinity | 10.3 | 1.542 / 55.5 | tube glass |
| 14 | infinity | 0 | air | inside of the tube, with the phosphor |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -1.105E-06 | 6.642E-10 | -2.522E-12 | 8.587E-16 |
| 4 | 0 | 2.228E-07 | 2.061E-10 | -1.937E-12 | 7.969E-16 |
| 11 | -1 | 8.443E-07 | -2.894E-09 | 1.602E-12 | -9.741E-16 |
| 12 | -0.5 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 82.433 | mm | 0.33 | printed | example 3 in text.md |
| magnification | magnification |  | -0.0961 |  | 0.000384 | printed | example 3 in text.md |
| bf | paraxial image, from the phosphor (last surface) |  | 0 | mm | 1.1 | printed | example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The exponent of the r^6 term of surface 3 is cut off in the text. It is -9, as the ray trace
  shows.
- The index of the fourth lens is missing in the text. It is 1.589, as in example 2, with the same
  Abbe number of 61.3; then the focal length fits.
- The distance of the screen is not printed. It is calculated from the printed magnification.
- The paraxial image lies 0.84 mm behind the phosphor.
- The table was read by an AI from the text of the patent and traced before it was taken.
