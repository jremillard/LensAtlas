# Video zoom lens with a gradient-glass imaging group, embodiment 4

- lens: US4998807A/embodiment-4
- source: US4998807A
- example: Embodiment 4
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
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
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at infinity.
- Stop: surface 5.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: see the table.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | half field (deg) | d4 | d5 | d7 | d9 |
|---|---|---|---|---|---|---|
| 1 | 8 | 26.6 | 30.236 | 13.498 | 8.452 | 0.999691 |
| 2 | 12 | not given | 13.566 | 10.446 | 11.504 | 0.998717 |
| 3 | 24 | 9.5 | 3 | 1.29 | 20.66 | 0.993126 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -96.1681 | 2 | 1.51633/64.15 | asphere |
| 2 | 8.1766 | 2.4593 | air |  |
| 3 | 10.2702 | 4.477 | 1.67270/32.10 |  |
| 4 | 16.1041 | d4 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | 20.2837 | 14.3773 | gradient 1 |  |
| 7 | -17.2565 | d7 | air |  |
| 8 | infinity | 16.5 | 1.51633/64.15 |  |
| 9 | infinity | d9 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 2.4363E-05 | 4.1233E-07 |

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.60311 | 1.3096E-04 | 4.2598E-06 | 2.0436E-08 |
| 1 | 0.4861 | 1.61002 | 1.5976E-04 | 4.2598E-06 | 2.0407E-08 |
| 1 | 0.6563 | 1.60008 | 1.1862E-04 | 4.2598E-06 | 2.0448E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8 | mm | 0.032 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 12 | mm | 0.048 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 24 | mm | 0.096 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
