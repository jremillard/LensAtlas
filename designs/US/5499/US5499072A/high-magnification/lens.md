# Camera viewfinder with a turning lens, 1x, 3 elements

- lens: US5499072A/high-magnification
- source: US5499072A
- example: High magnification position
- type: viewfinder
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder that changes its magnification by turning a lens instead of sliding it. The front lens
is a block with four optical faces. In this position the light passes two of them; after a quarter
turn it passes the other two, a negative lens comes in front, and the magnification is about a
third. From the patent "Variable magnification finder".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 20 behind surface 6, as printed in the patent.
- Aperture: not given in the text. The pupil of the eye is about 3 mm wide.
- Half field: 8.55 degrees.
- Image plane: the viewfinder makes a far virtual image for the eye. The last thickness is its
  paraxial distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.46 | 14 | 1.492 / 57.2 | four-sided lens, turned, asphere |
| 2 | 9.25 | 5.2 | air | asphere |
| 3 | 33.54 | 1.2 | 1.492 / 57.2 | half-transparent mirror for the frame |
| 4 | 25.31 | 10 | air |  |
| 5 | 25 | 2 | 1.492 / 57.2 | lens with the frame marks |
| 6 | 143.86 | -959.482 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | -1.74E-05 | -7.75E-08 |
| 2 | 0 | -1.23E-04 | -2.02E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | angular magnification |  | 1 |  | 0.02 | printed | text behind the tables ("1.0 times") |
| diopter | convergence of the light at the eye |  | -1 | 1/m | 0.1 | printed | text behind the tables ("-1 Diopter") |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Half field: the patent prints 17.1 degrees at the eye as the full angle across the corners. The
  magnification is 1, so it is the same in front.
- From the table the angular magnification is 1.012 and the light leaves with -1.04 dioptres.
- The low magnification position is left out: its table gives a magnification of 0.350 and -0.63
  dioptres, while 0.333 and -1 are printed. No single misprint explains both.
- The table was read by an AI from the text of the patent and traced before it was taken.
