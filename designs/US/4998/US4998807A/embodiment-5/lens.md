# Video zoom lens with a gradient-glass imaging group, embodiment 5

- lens: US4998807A/embodiment-5
- source: US4998807A
- example: Embodiment 5
- type: zoom lens
- elements: 3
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
- Stop: surface 3.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: see the table.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | half field (deg) | d2 | d3 | d5 |
|---|---|---|---|---|---|
| 1 | 9.5 | 22.8 | 26.546 | 4.147 | 4.705 |
| 2 | 12 | not given | 15.702 | 3.09 | 5.761 |
| 3 | 19 | 11.9 | 2 | 0.132 | 8.719 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.72 | 2.0214 | gradient 1 |  |
| 2 | 25.2397 | d2 | air |  |
| 3 | infinity | d3 | air | stop |
| 4 | 29.729 | 13.4425 | gradient 2 |  |
| 5 | -15.2794 | d5 | air |  |
| 6 | infinity | 15.5 | 1.51633/64.15 |  |
| 7 | infinity | 0.999555 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.60342 | 3.4395E-03 | -1.0439E-05 | 0 |
| 1 | 0.4861 | 1.61462 | 3.4636E-03 | -1.1887E-05 | 0 |
| 1 | 0.6563 | 1.59875 | 3.4292E-03 | -9.8184E-06 | 0 |
| 2 | 0.5876 | 1.697 | -2.7791E-04 | 5.6526E-06 | -6.2149E-08 |
| 2 | 0.4861 | 1.70705 | -2.4005E-04 | 5.6108E-06 | -6.273E-08 |
| 2 | 0.6563 | 1.69268 | -2.9414E-04 | 5.6705E-06 | -6.19E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.5 | mm | 0.038 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 12 | mm | 0.048 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 19 | mm | 0.076 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
