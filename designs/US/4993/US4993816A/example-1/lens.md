# Projection television lens, 6 lenses, F/0.99, f = 82.577 mm

- lens: US4993816A/example-1
- source: US4993816A
- example: example 1, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 82.577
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

- Object at a distance of 980.63 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 92.93 | 16.25 | 1.639 / 55.5 |  |
| 2 | 815.72 | 1 | air |  |
| 3 | 63.43 | 6 | 1.492 / 61.3 | asphere |
| 4 | 87.86 | 6.54 | air | asphere |
| 5 | 409.75 | 4 | 1.728 / 28.3 |  |
| 6 | 76.16 | 13.17 | air |  |
| 7 | 89.42 | 20.5 | 1.589 / 61.3 |  |
| 8 | -95.11 | 11.88 | air |  |
| 9 | -211.89 | 8.5 | 1.517 / 64.2 |  |
| 10 | -83.9 | 31.12 | air |  |
| 11 | -30.66 | 3.2 | 1.491 / 58.2 | asphere |
| 12 | -35.5 | 5 | 1.438 / 63.8 | cooling liquid, asphere |
| 13 | infinity | 10.3 | 1.542 / 55.5 | tube glass |
| 14 | infinity | 0 | air | inside of the tube, with the phosphor |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -1.165E-06 | 1.537E-09 | -2.964E-12 | 9.118E-16 |
| 4 | 0 | -1.885E-07 | 1.777E-09 | -2.939E-12 | 9.841E-16 |
| 11 | -1 | 4.343E-07 | -3.192E-09 | 1.86E-12 | -7.189E-16 |
| 12 | -0.5 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 82.577 | mm | 0.33 | printed | example 1 in text.md |
| magnification | magnification |  | -0.0961 |  | 0.000384 | printed | example 1 in text.md |
| bf | paraxial image, from the phosphor (last surface) |  | 0 | mm | 1.63 | printed | example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index of the fourth lens is missing in the text. It is 1.589, as in example 2, with the same
  Abbe number of 61.3; then the focal length fits.
- The Abbe number of the first lens is printed as -1.23. In the other examples it is 55.5.
- The r^10 term of surface 3 is printed as 0.9118e-5, with a digit of the exponent lost. It is
  0.9118e-15.
- The distance of the screen is not printed. It is calculated from the printed magnification.
- The paraxial image lies 1.3 mm behind the phosphor.
- The table was read by an AI from the text of the patent and traced before it was taken.
