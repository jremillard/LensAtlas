# Video zoom lens with one gradient-glass lens, embodiment 1

- lens: US5313328A/embodiment-1
- source: US5313328A
- example: Embodiment 1
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A fast zoom lens for a video camera. One lens is made of gradient glass, whose surfaces and whose
material act against each other: the lens has hardly any power, but it corrects the aberrations of
the others. From Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at infinity.
- Stop: surface 9.
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d6 | d8 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 9 | 2.8 | 25 | 0.6 | 4.509 | 11.364 | 1.964 |
| 2 | 18 | 2.8 | not given | 7.063 | 1.255 | 4.423 | 5.697 |
| 3 | 27 | 2.8 | 8.85 | 10.841 | 0.601 | 0.607 | 6.39 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.6076 | 4.9781 | gradient 1 |  |
| 2 | -436.2224 | d2 | air |  |
| 3 | 29.3077 | 0.775 | 1.69700/48.51 |  |
| 4 | 7.7228 | 3.4004 | air |  |
| 5 | -14.5061 | 0.8 | 1.69680/55.52 |  |
| 6 | 27.6375 | d6 | air |  |
| 7 | 17.9053 | 1.6006 | 1.85026/32.28 |  |
| 8 | infinity | d8 | air |  |
| 9 | infinity | 0.7011 | air | stop |
| 10 | 9.7317 | 4.0018 | 1.74950/35.27 |  |
| 11 | -30.7988 | 0.9808 | air |  |
| 12 | -11.1808 | 1.5488 | 1.84666/23.78 |  |
| 13 | 12.2735 | 2.0131 | air |  |
| 14 | 83.7015 | 2.7001 | 1.69680/55.52 |  |
| 15 | -12.5269 | 0.1001 | air |  |
| 16 | 25.4098 | 2.0046 | 1.69680/55.52 |  |
| 17 | -45.6802 | d17 | air |  |
| 18 | infinity | 7.9 | 1.51633/64.15 |  |
| 19 | infinity | 1 | 1.51633/64.15 |  |
| 20 | infinity | 5.1 | 1.54771/62.83 |  |
| 21 | infinity | 0.9 | air |  |
| 22 | infinity | 0.7 | 1.51633/64.15 |  |
| 23 | infinity | 0.31 | air |  |
| 24 | infinity | 0.6 | 1.48749/70.20 |  |
| 25 | infinity | 0.1345018 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.6516 | 4.9186E-05 | 8.0336E-07 | 1.2008E-08 |
| 1 | 0.4861 | 1.65934 | 5.2629E-05 | 8.596E-07 | 1.2849E-08 |
| 1 | 0.6563 | 1.64821 | 4.7711E-05 | 7.7926E-07 | 1.1648E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9 | mm | 0.036 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 18 | mm | 0.072 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 27 | mm | 0.108 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
