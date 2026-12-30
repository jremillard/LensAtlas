# Relay viewfinder for a single-lens reflex camera, 5 lenses

- lens: US5982561A/embodiment-1
- source: US5982561A
- example: Embodiment 1 in text.md
- type: viewfinder
- elements: 5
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
| 1 | 11.196 | 2.8 | 1.493 / 57.82 | element 1 |
| 2 | -13.333 | 0.4 | air |  |
| 3 | -12.915 | 1 | 1.626 / 24.01 | element 2, asphere |
| 4 | 11.413 | 1.6 | air |  |
| 5 | infinity | 5.4 | air | stop |
| 6 | 20.221 | 3.8 | 1.527 / 56.38 | element 3 |
| 7 | -9.898 | 20.844 | air | asphere |
| 8 | infinity | 7.763 | air | second picture of the screen |
| 9 | 23.984 | 3.5 | 1.493 / 57.82 | element 4, asphere |
| 10 | -28.571 | 10.95 | air |  |
| 11 | 31.844 | 3.7 | 1.493 / 57.82 | element 5, asphere |
| 12 | -22.954 | 18 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0.908 | -2.19E-04 | 5.37E-06 | 0 |
| 7 | 0.123 | 1.73E-04 | 1.99E-06 | -5.67E-10 |
| 9 | -11.989 | 0 | 0 | 0 |
| 11 | -35.683 | 7.11E-05 | -6.29E-07 | 1.61E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length of the whole viewfinder |  | -53.78 | mm | 0.45 | printed | Table 5 in text.md |
| eyepiece | focal length of surfaces 9 to 12 |  | 18.25 | mm | 0.03 | printed | Table 5 in text.md |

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
