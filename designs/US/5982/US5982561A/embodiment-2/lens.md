# Relay viewfinder for a single-lens reflex camera, 6 lenses

- lens: US5982561A/embodiment-2
- source: US5982561A
- example: Embodiment 2 in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Minolta for a single-lens reflex camera without a roof prism. A relay lens of three
elements images the focusing screen once more and turns the picture upright, and an eyepiece shows
it to the eye.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 48.2 from surface 1.
- Stop: surface 5.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 mm for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.1959 | 2.8 | 1.493 / 57.82 | element 1 |
| 2 | -13.3333 | 0.4 | air |  |
| 3 | -12.915 | 1 | 1.626 / 24.01 | element 2, asphere |
| 4 | 11.4129 | 1.6 | air |  |
| 5 | infinity | 5.4 | air | stop |
| 6 | 20.2211 | 3.8 | 1.527 / 56.38 | element 3 |
| 7 | -9.898 | 20.8438 | air | asphere |
| 8 | infinity | 16.1543 | air | second picture of the screen |
| 9 | 25 | 6 | 1.527 / 56.38 | element 4, asphere |
| 10 | -28.5714 | 6.80051 | air |  |
| 11 | 48.662 | 3.8 | 1.716 / 53.94 | element 5, asphere |
| 12 | -26.3797 | 2.84319 | air |  |
| 13 | -21.182 | 1 | 1.757 / 25.14 | element 6, asphere |
| 14 | -134.573 | 15 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0.908 | -2.19E-04 | 5.37E-06 | 0 |
| 7 | 0.123 | 1.73E-04 | 1.99E-06 | -5.67E-10 |
| 9 | -1.727 | 0 | 0 | 0 |
| 11 | -85.865 | 3.91E-05 | -6.06E-07 | 1.21E-09 |
| 13 | -2.619 | -1.12E-05 | 2.29E-07 | -5.53E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length of the whole viewfinder |  | -57.96 | mm | 0.45 | printed | Table 5 in text.md |
| eyepiece | focal length of surfaces 9 to 14 |  | 19.5 | mm | 0.03 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for the focusing screen at 48.2 mm: the light leaves with -1.08 diopters; the
  aberration curves of the patent are for -1 diopter.
- Epsilon in the patent is 1 + K (1 is a sphere).
- The patent prints relay magnifications of -0.36 to -0.45, and viewfinder magnifications of -2.5 to
  -2.8, which belong to its own definition (250 mm divided by the focal length of the whole finder
  would be larger); not compared.
- The table was read by an AI from the text of the patent and traced before it was taken.
