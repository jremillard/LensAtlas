# Relay viewfinder for a single-lens reflex camera, 6 lenses

- lens: US5982561A/embodiment-3
- source: US5982561A
- example: Embodiment 3 in text.md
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
| 1 | 8.367 | 3.2 | 1.7 / 56.47 | element 1 |
| 2 | -76.191 | 1.3 | air |  |
| 3 | -11.922 | 1 | 1.588 / 30.36 | element 2, asphere |
| 4 | 6.47 | 3.6 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 35.739 | 3.1 | 1.758 / 51.57 | element 3 |
| 7 | -10.981 | 20.312 | air |  |
| 8 | infinity | 7.188 | air | second picture of the screen |
| 9 | 18.454 | 7.2 | 1.527 / 56.38 | element 4 |
| 10 | -15.463 | 11 | air | asphere |
| 11 | 111.686 | 1 | 1.843 / 21 | element 5 |
| 12 | 19.943 | 3.3 | air |  |
| 13 | 31.126 | 3.8 | 1.758 / 51.57 | element 6 |
| 14 | -31.126 | 13 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | -1.45E-04 | 1.11E-05 |
| 10 | 0 | 9.7E-05 | 2.73E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length of the whole viewfinder |  | -46.9 | mm | 0.45 | printed | Table 5 in text.md |
| eyepiece | focal length of surfaces 9 to 14 |  | 20 | mm | 0.03 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for the focusing screen at 48.2 mm: the light leaves with -1.05 diopters; the
  aberration curves of the patent are for -1 diopter.
- Epsilon in the patent is 1 + K (1 is a sphere).
- The patent prints relay magnifications of -0.36 to -0.45, and viewfinder magnifications of -2.5 to
  -2.8, which belong to its own definition (250 mm divided by the focal length of the whole finder
  would be larger); not compared.
- The table was read by an AI from the text of the patent and traced before it was taken.
