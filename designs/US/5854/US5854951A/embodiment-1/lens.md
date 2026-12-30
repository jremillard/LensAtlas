# Camera viewfinder with two magnifications, 0.50 and 0.56 times, 4 elements

- lens: US5854951A/embodiment-1
- source: US5854951A
- example: Embodiment 1 in text.md
- type: viewfinder
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A camera viewfinder by Olympus from the patent "Finder" with 4 elements and one aspheric surface.
One lens of the eyepiece moves between two places to enlarge the picture 0.50 or 0.56 times.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 mm for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | d5 | d7 |
|---|---|---|
| 1 | 30.507 | 1 |
| 2 | 28.9339 | 2.5727 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -186.7059 | 4 | 1.6968 / 55.53 | element 1 |
| 2 | -19.3597 | 2 | air | asphere |
| 3 | 14.3443 | 21.3509 | 1.51633 / 64.15 | element 2 |
| 4 | -28 | 0.1 | air |  |
| 5 | infinity | d5 | air | field frame |
| 6 | 21.0074 | 3 | 1.6968 / 55.53 | element 3 |
| 7 | -20.4099 | d7 | air |  |
| 8 | -14.2906 | 1 | 1.65844 / 50.86 | element 4 |
| 9 | -67.572 | 8 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 1 | 9.3987E-05 | -1.6295E-06 | 6.6035E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.505 |  | 0.006 | printed | Embodiment 1 in text.md |
| focal_length_eyepiece_1 | focal length of the eyepiece, surfaces 6 to 9 | position 1 | 30 | mm | 0.12 | printed | text of the first embodiment |
| focal_length_eyepiece_2 | focal length of the eyepiece, surfaces 6 to 9 | position 2 | 27 | mm | 0.11 | printed | text of the first embodiment |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.504, 0.559 in the positions 1 to 2; the
  light reaches the eye with -0.50 diopters. The picture is upside down in the calculation (minus
  sign); the prism of the real finder turns it upright.
- The table is developed straight; the prism that turns the picture upright is not in it.
- The field frame at surface 5 is the picture of the objective, focal length 15.0 mm.
- Misprint in the text: the table calls the position with d5 = 28.9339 "standard" and the other
  "magnified". The calculation shows the opposite: 28.9339 gives the shorter eyepiece (27 mm) and
  the larger picture. Position 1 here is the weaker one, printed as 0.505 times and 30 mm.
- The printed magnification of the stronger position, 0.51, does not fit the printed 27 mm: 15.0/27
  is 0.556, and the calculation gives 0.559. Probably 0.56 was meant.
- The table was read by an AI from the text of the patent and traced before it was taken.
