# Video zoom lens with gradient glass and an ordinary lens against its color error, embodiment 6

- lens: US5995295A/embodiment-6
- source: US5995295A
- example: Embodiment 6
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A fast zoom lens for a video camera. One thin plate of gradient glass is in its main group. The
gradient glass does most of the focusing, and a lens of ordinary glass corrects its color error.
From Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at infinity.
- Stop: surface 12.
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d17 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 8.99 | 2 | 25.5 | 1.5 | 40.187 | 8.242 | 3.195 |
| 2 | 23.54 | 2 | 10 | 23.327 | 18.356 | 5.421 | 6.018 |
| 3 | 72.01 | 2 | 3.2 | 39.68 | 2 | 9.347 | 2.092 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.9216 | 1.8 | 1.84666/23.78 |  |
| 2 | 37.1745 | 5.5 | 1.61800/63.39 |  |
| 3 | 411.4915 | 0.2 | air |  |
| 4 | 35.4817 | 4.2 | 1.49700/81.61 |  |
| 5 | 70.4018 | d5 | air |  |
| 6 | 78.8955 | 1 | 1.61800/63.39 |  |
| 7 | 10.149 | 5.4 | air |  |
| 8 | -39.878 | 1 | 1.61800/63.39 |  |
| 9 | 50.0629 | 0.2 | air |  |
| 10 | 18.0611 | 2.87 | 1.83350/21.00 |  |
| 11 | 32.1135 | d11 | air |  |
| 12 | infinity | 6 | air | stop |
| 13 | 43.3128 | 4.4001 | 1.74100/52.65 |  |
| 14 | -124.7618 | 1 | air |  |
| 15 | -88.991 | 3.3028 | 1.69895/30.12 |  |
| 16 | infinity | 2.5105 | gradient 1 |  |
| 17 | infinity | d17 | air |  |
| 18 | 42.7284 | 1.8 | 1.78472/25.71 |  |
| 19 | 15.7567 | 7.8648 | 1.72916/54.68 |  |
| 20 | -45.1076 | d20 | air |  |
| 21 | infinity | 5 | 1.51633/64.15 |  |
| 22 | infinity | 11.39597 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.7 | -2.6527E-03 | 3.9061E-06 | 5.9043E-09 |
| 1 | 0.4861 | 1.70891 | -2.6242E-03 | 3.9061E-06 | 5.9043E-09 |
| 1 | 0.6563 | 1.69618 | -2.6649E-03 | 3.9061E-06 | 5.9043E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.99 | mm | 0.036 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 23.54 | mm | 0.0942 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 72.01 | mm | 0.288 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
- Corrected on 2026-12-30: the half field is 10 at position 2 and 3.2 at position 3; LensAtlas had
  not given and 10 before, because the patent prints full angles of 51, 20 and 6.4 degrees, and the
  middle one was given to the third position. Text of the patent.
