# Video zoom lens with a gradient-glass imaging group, embodiment 6

- lens: US4998807A/embodiment-6
- source: US4998807A
- example: Embodiment 6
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
- Stop: surface 3.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: see the table.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | half field (deg) | d2 | d3 | d7 |
|---|---|---|---|---|---|
| 1 | 10 | 21.8 | 23.812 | 13.636 | 5.315 |
| 2 | 17 | not given | 6.34 | 9.214 | 9.738 |
| 3 | 30 | 7.6 | 1 | 1 | 17.952 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 187.2539 | 3.5464 | gradient 1 |  |
| 2 | 181.7704 | d2 | air |  |
| 3 | infinity | d3 | air | stop |
| 4 | 20.4851 | 14.2578 | gradient 2 |  |
| 5 | -17.5012 | 1.0407 | air |  |
| 6 | -33.5196 | 1.9182 | 1.56444/43.78 |  |
| 7 | -221.3527 | d7 | air |  |
| 8 | infinity | 15.5 | 1.51633/64.15 |  |
| 9 | infinity | 1.000177 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.53172 | 4.7873E-03 | -5.3793E-07 |
| 1 | 0.4861 | 1.53933 | 4.7873E-03 | -5.3793E-07 |
| 1 | 0.6563 | 1.52845 | 4.7873E-03 | -5.3793E-07 |
| 2 | 0.5876 | 1.60311 | -4.2964E-04 | 2.598E-06 |
| 2 | 0.4861 | 1.61002 | -4.1283E-04 | 2.6217E-06 |
| 2 | 0.6563 | 1.60008 | -4.3685E-04 | 2.5878E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.04 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 17 | mm | 0.068 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 30 | mm | 0.12 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints N1 of the second gradient at 656.28 nm with a power of ten that is 100 times too
  small next to the other two wavelengths. It is corrected here; the d line is not touched.
- The table was read by an AI from the text of the patent and traced before it was taken.
