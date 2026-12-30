# Video zoom lens with a gradient-glass imaging group, embodiment 3

- lens: US4998807A/embodiment-3
- source: US4998807A
- example: Embodiment 3
- type: zoom lens
- elements: 4
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a video camera. The last group, which forms the picture, is a single lens of
gradient glass, where usual video zooms have five or more lenses. The plane plate at the end stands
for the filters. From Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at infinity.
- Stop: surface 5.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: see the table.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | half field (deg) | d2 | d4 |
|---|---|---|---|---|
| 1 | 9.26 | 23.4 | 1 | 18.069 |
| 2 | 15.2 | not given | 8.847 | 12.965 |
| 3 | 26.22 | 8.7 | 13.989 | 3.496 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.3301 | 4.6034 | gradient 1 |  |
| 2 | -1747.0483 | d2 | air |  |
| 3 | -633.3314 | 2.4994 | gradient 2 |  |
| 4 | 8.604 | d4 | air |  |
| 5 | infinity | 4.4127 | air | stop |
| 6 | 30.5022 | 12.8586 | gradient 3 |  |
| 7 | -19.7329 | 4.5693 | air |  |
| 8 | infinity | 15.5 | 1.51633/64.15 |  |
| 9 | infinity | -0.002738917 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.62299 | -1.6255E-04 | -7.0256E-07 |
| 1 | 0.4861 | 1.63045 | -1.6263E-04 | -2.5438E-07 |
| 1 | 0.6563 | 1.61974 | -1.6251E-04 | -8.9464E-07 |
| 2 | 0.5876 | 1.68893 | -4.1074E-04 | -3.22E-07 |
| 2 | 0.4861 | 1.70465 | -6.0613E-04 | -2.6437E-07 |
| 2 | 0.6563 | 1.68248 | -3.27E-04 | -3.467E-07 |
| 3 | 0.5876 | 1.6485 | -1.3197E-03 | 4.5398E-07 |
| 3 | 0.4861 | 1.65704 | -1.302E-03 | 4.5399E-07 |
| 3 | 0.6563 | 1.64481 | -1.3273E-03 | 4.5397E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.26 | mm | 0.037 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 15.2 | mm | 0.0608 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 26.22 | mm | 0.105 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
