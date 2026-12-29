# Projection television lens, 6 lenses, for magnifications of 13 to 58

- lens: US6061185A/example
- source: US6061185A
- example: example, tables 1 to 3, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for a projection television, by Fuji Photo Optical. It throws the picture of a small, very
bright picture tube onto a large screen; a set has three of them, for red, green and blue. Three
groups move by different amounts, so that the same lens serves screens of very different size. The
table runs from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | object distance | d2 | d8 | d10 |
|---|---|---|---|---|
| 1 | 1996.8 | 53.472 | 21.564 | 48.495 |
| 2 | 3351.5 | 52.019 | 22.546 | 44.028 |
| 3 | 8479.6 | 50.363 | 23.668 | 39.444 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 116.5818 | 10 | 1.4910 / 57.6 | asphere |
| 2 | 149.146 | d2 | air | asphere |
| 3 | 117.7128 | 28.72193 | 1.5891 / 61.2 |  |
| 4 | -327.9473 | 1.00422 | air |  |
| 5 | -1952.6521 | 6.50411 | 1.8052 / 25.5 |  |
| 6 | 133.5159 | 6.73983 | air |  |
| 7 | 87.2099 | 29.87162 | 1.5891 / 61.2 |  |
| 8 | -1095.439 | d8 | air |  |
| 9 | 133.4135 | 10 | 1.4910 / 57.6 | asphere |
| 10 | 130.0155 | d10 | air | asphere |
| 11 | -55.1509 | 4 | 1.5067 / 50.2 | asphere |
| 12 | -66.47 | 8 | 1.4383 / 60.7 | liquid |
| 13 | infinity | 10.3 | 1.5688 / 56.0 | face plate of the tube |
| 14 | infinity | 0 | air | inside of the tube, with the phosphor |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.71519E-07 | -1.066398E-10 | -1.086259E-14 | 2.872017E-18 |
| 2 | 0 | -1.819931E-07 | -1.265557E-10 | 3.076731E-16 | 1.973677E-18 |
| 9 | 0 | -7.606231E-07 | -4.117777E-10 | -3.939333E-14 | 4.065615E-17 |
| 10 | 0 | -2.399303E-07 | -5.268678E-10 | 6.518539E-14 | 1.403711E-17 |
| 11 | 0 | 4.958181E-07 | 1.829423E-11 | -4.928216E-14 | 1.073369E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification_1 | magnification, position 1 | 1 | -0.07485 |  | 0.000299 | printed | Table 2 in text.md |
| magnification_2 | magnification, position 2 | 2 | -0.043995 |  | 0.000176 | printed | Table 2 in text.md |
| magnification_3 | magnification, position 3 | 3 | -0.017241 |  | 6.9e-05 | printed | Table 2 in text.md |
| bf_1 | paraxial image, from the phosphor (last surface), position 1 | 1 | 0 | mm | 0.06 | printed | Table 2 in text.md |
| bf_2 | paraxial image, from the phosphor (last surface), position 2 | 2 | 0 | mm | 0.06 | printed | Table 2 in text.md |
| bf_3 | paraxial image, from the phosphor (last surface), position 3 | 3 | 0 | mm | 0.75 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the magnification from the tube to the screen: 13.36, 22.73 and 58.00. Here the
  light runs the other way, so the values are turned over.
- The distance of the screen is not printed. It is calculated from the printed magnification.
- The paraxial image lies -0.04, -0.04 and 0.55 mm from the phosphor in the three positions.
- The patent calls k = 1 of all aspheres "eccentricity". In its formula the conic constant is K = k
  - 1, so K = 0. With this K the rays meet within 0.2 mm at F/1.2.
- The patent gives no focal length. A ray tracer gives 134.4, 138.3 and 142.5 mm for the three
  positions.
- A radius of 0.0 in the table means a flat surface.
- The table was read by an AI from the text of the patent and traced before it was taken.
