# Video zoom lens with a gradient-glass rear group, embodiment 1

- lens: US5080473A/embodiment-1
- source: US5080473A
- example: Embodiment 1
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: radial gradient index, model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A fast zoom lens for a video camera, with four groups. A lens of gradient glass in the rear group,
whose index grows with the distance from the axis, shortens the lens. From Olympus.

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
- Stop: surface 13.
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 9 | 2.8 | 23.5 | 1 | 14.348 | 1 |
| 2 | 20 | 2.8 | not given | 9.371 | 3.106 | 3.871 |
| 3 | 45 | 2.8 | 5.1 | 15.048 | 0.3 | 1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 120.8794 | 1.3177 | 1.84666/23.88 |  |
| 2 | 27.8756 | 5 | 1.60311/60.70 |  |
| 3 | -59.7085 | 0.15 | air |  |
| 4 | 20.6484 | 3 | 1.69680/55.52 |  |
| 5 | 64.489 | d5 | air |  |
| 6 | 50.8491 | 1 | 1.74100/52.68 |  |
| 7 | 10.3632 | 2.8 | air |  |
| 8 | -12.114 | 0.9 | 1.69680/55.52 | asphere |
| 9 | 27.5291 | 2 | 1.84666/23.78 |  |
| 10 | 130.4203 | d10 | air |  |
| 11 | -39.5583 | 1 | 1.69680/55.52 |  |
| 12 | 76.5498 | d12 | air |  |
| 13 | infinity | 0.1493 | air | stop |
| 14 | 21.6015 | 2 | 1.78472/25.71 |  |
| 15 | -40.3112 | 0.85 | air |  |
| 16 | 10.4268 | 1.5 | 1.80100/34.97 |  |
| 17 | 32.9138 | 3.6791 | air |  |
| 18 | -97.8524 | 3.6234 | gradient 1 |  |
| 19 | 14.8237 | 1.5 | air |  |
| 20 | 18.3806 | 2 | 1.69680/55.52 |  |
| 21 | -24.5821 | 0.15 | air |  |
| 22 | 227.6187 | 2 | 1.69680/55.52 |  |
| 23 | -28.7295 | 13.57822 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | 4.5455E-05 | 9.2907E-07 | -5.7758E-08 |

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.56965 | 8E-03 | 1E-09 | 1E-16 |
| 1 | 0.4861 | 1.57775 | 8.56E-03 | 1.07E-09 | 1.07E-16 |
| 1 | 0.6563 | 1.5662 | 7.76E-03 | 9.7E-10 | 9.7E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9 | mm | 0.036 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 20 | mm | 0.08 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 45 | mm | 0.18 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The thickness of surface 18 is missing in the text of the table (d_18 = is followed by n_10). It
  is calculated from the printed focal lengths of positions 2 and 3, which one thickness makes right
  together.
- The printed `f_1` does not follow: with the ratio of the three focal lengths that the table gives,
  position 1 has 9.27 mm. The heading says 9 mm, rounded.
- The table was read by an AI from the text of the patent and traced before it was taken.
