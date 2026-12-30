# Two-group zoom lens with gradient glass, embodiment 1

- lens: US4976521A/embodiment-1
- source: US4976521A
- example: Embodiment 1
- type: zoom lens
- elements: 5
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A short zoom lens with a negative front group and a positive rear group, for a small image format
such as a video camera. The front group is a single lens of gradient glass in most embodiments;
without the gradient it would color the picture. From Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at infinity.
- Stop: surface 3.
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d3 | d11 |
|---|---|---|---|---|---|---|
| 1 | 12 | 2.8 | 18.5 | 14.764 | 18.944 | 21.7212 |
| 2 | 20.5 | not given | not given | 1.269 | 12.418 | 28.2472 |
| 3 | 36 | 5.8 | 6.5 | 1 | 0.518 | 40.1469 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9000 | 2.7724 | gradient 1 |  |
| 2 | -9000 | d2 | air |  |
| 3 | infinity | d3 | air | stop |
| 4 | 17.3581 | 5.1368 | 1.73520/41.08 |  |
| 5 | -16.5363 | 0.214 | air |  |
| 6 | -15.6003 | 7.9086 | 1.76182/26.55 |  |
| 7 | 15.1388 | 2 | air |  |
| 8 | 77.5161 | 2 | 1.69700/48.51 |  |
| 9 | -32.3826 | 0.1437 | air |  |
| 10 | 17.5789 | 2 | 1.69680/55.52 |  |
| 11 | 108.9969 | d11 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 | N4 |
|---|---|---|---|---|---|---|
| 1 | 0.5876 | 1.5927 | 6.5208E-03 | 1.3327E-06 | 2.0399E-08 | -2.9211E-09 |
| 1 | 0.4861 | 1.60459 | 6.5331E-03 | 1.3327E-06 | 2.0399E-08 | -2.9211E-09 |
| 1 | 0.6563 | 1.5878 | 6.5156E-03 | 1.3327E-06 | 2.0399E-08 | -2.9211E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12 | mm | 0.048 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 20.5 | mm | 0.082 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 36 | mm | 0.144 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
