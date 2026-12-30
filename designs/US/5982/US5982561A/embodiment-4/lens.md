# Relay viewfinder for a single-lens reflex camera, 6 lenses

- lens: US5982561A/embodiment-4
- source: US5982561A
- example: Embodiment 4 in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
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

- Object at a distance of 46.8 from surface 1.
- Stop: surface 5.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 mm for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.811 | 3.4 | 1.716 / 53.94 | element 1 |
| 2 | -30.333 | 0.8 | air |  |
| 3 | -10.315 | 1 | 1.588 / 30.36 | element 2, asphere |
| 4 | 5.498 | 0.8 | air |  |
| 5 | infinity | 3.4 | air | stop |
| 6 | 32.114 | 2.8 | 1.716 / 53.94 | element 3 |
| 7 | -10.085 | 18.259 | air |  |
| 8 | infinity | 9.141 | air | second picture of the screen |
| 9 | 16.952 | 6.8 | 1.527 / 56.38 | element 4 |
| 10 | -17.045 | 9.002 | air | asphere |
| 11 | 91.881 | 1 | 1.843 / 21 | element 5 |
| 12 | 19.106 | 4.4 | air |  |
| 13 | 25.007 | 3.8 | 1.716 / 53.94 | element 6 |
| 14 | -47.427 | 15 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | -1.6 | -2.7E-04 | 1.32E-05 |
| 10 | -1.9 | 6.1E-05 | 1.2E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length of the whole viewfinder |  | -50.79 | mm | 0.45 | printed | Table 5 in text.md |
| eyepiece | focal length of surfaces 9 to 14 |  | 20 | mm | 0.03 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for the focusing screen at 46.8 mm: the light leaves with -1.13 diopters; the
  aberration curves of the patent are for -1 diopter.
- Epsilon in the patent is 1 + K (1 is a sphere).
- The patent prints relay magnifications of -0.36 to -0.45, and viewfinder magnifications of -2.5 to
  -2.8, which belong to its own definition (250 mm divided by the focal length of the whole finder
  would be larger); not compared.
- The table was read by an AI from the text of the patent and traced before it was taken.
