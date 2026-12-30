# Video zoom lens with a gradient-glass imaging group, embodiment 1

- lens: US4998807A/embodiment-1
- source: US4998807A
- example: Embodiment 1
- type: zoom lens
- elements: 6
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
- Stop: surface 9.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: see the table.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | half field (deg) | d2 | d6 | d8 |
|---|---|---|---|---|---|
| 1 | 9.5 | 22.8 | 0.6 | 0.8 | 15.598 |
| 2 | 16 | not given | 8.335 | 1.316 | 7.348 |
| 3 | 27 | 8.4 | 14.798 | 0.8 | 1.4 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.4197 | 5.7977 | gradient 1 |  |
| 2 | 110.3127 | d2 | air |  |
| 3 | 18.5063 | 1.4264 | 1.71300/53.84 |  |
| 4 | 6.9976 | 2.8241 | air |  |
| 5 | -38.6029 | 1.1139 | 1.67790/55.33 |  |
| 6 | 11.224 | d6 | air |  |
| 7 | 11.7632 | 2.5653 | 1.84666/23.88 |  |
| 8 | 60.6966 | d8 | air |  |
| 9 | infinity | 6.0933 | air | stop |
| 10 | 26.2127 | 8.9831 | gradient 2 |  |
| 11 | -22.5446 | 5.1165 | air |  |
| 12 | infinity | 16.5 | 1.51633/64.15 |  |
| 13 | infinity | 0.99975 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.72 | -1.7223E-04 | -1.8224E-07 |
| 1 | 0.4861 | 1.73001 | -1.4075E-04 | -1.8843E-07 |
| 1 | 0.6563 | 1.71568 | -1.8571E-04 | -1.7959E-07 |
| 2 | 0.5876 | 1.72 | -1.0522E-03 | 1.1291E-06 |
| 2 | 0.4861 | 1.73207 | -9.9627E-04 | 1.1378E-06 |
| 2 | 0.6563 | 1.71492 | -1.0761E-03 | 1.1254E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.5 | mm | 0.038 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 16 | mm | 0.064 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 27 | mm | 0.108 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
