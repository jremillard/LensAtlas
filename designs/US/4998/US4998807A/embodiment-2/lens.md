# Video zoom lens with a gradient-glass imaging group, embodiment 2

- lens: US4998807A/embodiment-2
- source: US4998807A
- example: Embodiment 2
- type: zoom lens
- elements: 5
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
- Stop: surface 7.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: see the table.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|---|
| 1 | 9.26 | 23.4 | 1 | 18.763 | 2.176 |
| 2 | 15.2 | not given | 9.122 | 12.744 | 0.072 |
| 3 | 26.22 | 8.7 | 13.695 | 2.47 | 5.774 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.4576 | 4.6812 | gradient 1 |  |
| 2 | 334.5494 | d2 | air |  |
| 3 | -831.9941 | 1.2065 | gradient 2 |  |
| 4 | 9.0955 | d4 | air |  |
| 5 | 31.1845 | 1 | 1.69680/55.52 |  |
| 6 | -70.1615 | d6 | air |  |
| 7 | infinity | 0.5 | air | stop |
| 8 | -59.7787 | 17.3988 | gradient 3 |  |
| 9 | -24.2335 | 0.5 | air |  |
| 10 | infinity | 15.5 | 1.51633/64.15 |  |
| 11 | infinity | -0.0002851623 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.62299 | -1.3447E-04 | -3.085E-07 |
| 1 | 0.4861 | 1.63045 | -1.3723E-04 | -1.3071E-07 |
| 1 | 0.6563 | 1.61974 | -1.3329E-04 | -3.8469E-07 |
| 2 | 0.5876 | 1.66755 | -2.8113E-04 | -4.1955E-06 |
| 2 | 0.4861 | 1.67877 | -4.6003E-04 | -2.0977E-06 |
| 2 | 0.6563 | 1.66284 | -2.0446E-04 | -5.0945E-06 |
| 3 | 0.5876 | 1.6485 | -1.6207E-03 | 1.8936E-06 |
| 3 | 0.4861 | 1.65704 | -1.6035E-03 | 1.8789E-06 |
| 3 | 0.6563 | 1.64481 | -1.628E-03 | 1.8999E-06 |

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
