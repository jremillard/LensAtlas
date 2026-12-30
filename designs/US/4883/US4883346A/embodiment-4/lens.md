# Zoom lens for compact cameras with gradient glass, embodiment 4

- lens: US4883346A/embodiment-4
- source: US4883346A
- example: Embodiment 4
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: radial gradient index, model glass
- configurations: 2
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens with two groups for a compact 35 mm camera. The rear group has negative power and stands
close to the film, which keeps the camera flat. Lenses of gradient glass whose index changes with
the distance from the axis share the work of the rear group and take away its distortion. The back
focal length at the short end is printed as well. From Olympus.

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
- Stop: surface 7.
- Aperture: see the table.
- Field: not given in the text.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d7 | d11 |
|---|---|---|---|---|
| 1 | 35 | 4.5 | 13.179 | 8.19975 |
| 2 | 70 | 5.6 | 1.411 | 46.3955 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.8319 | 1.23 | 1.75500/52.33 | asphere |
| 2 | 22.2428 | 2.1159 | air |  |
| 3 | -18.6804 | 1.2099 | gradient 1 |  |
| 4 | -35.6638 | 4.0095 | air |  |
| 5 | 429.9667 | 2.6946 | gradient 2 |  |
| 6 | -23.1479 | 0.3 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -36.5281 | 2.2723 | gradient 3 |  |
| 9 | -17.3089 | 3.7891 | air |  |
| 10 | -11.9236 | 1 | 1.77250/49.66 |  |
| 11 | -54.3284 | d11 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 1.3658E-06 | 2.8078E-08 | -2.3301E-10 |

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.80518 | -3.4843E-04 | 9.1674E-07 |
| 1 | 0.4861 | 1.82776 | -3.5083E-04 | 1.0222E-06 |
| 1 | 0.6563 | 1.7961 | -3.474E-04 | 8.7154E-07 |
| 2 | 0.5876 | 1.6425 | -1.7722E-03 | -7.1744E-06 |
| 2 | 0.4861 | 1.65015 | -1.7708E-03 | -7.2119E-06 |
| 2 | 0.6563 | 1.63914 | -1.7728E-03 | -7.1583E-06 |
| 3 | 0.5876 | 1.7495 | 1.8825E-03 | 9.2239E-06 |
| 3 | 0.4861 | 1.76453 | 1.8983E-03 | 9.6639E-06 |
| 3 | 0.6563 | 1.74328 | 1.8757E-03 | 9.0353E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35 | mm | 0.14 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | table of the variable spaces |
| bf_1 | back focal length | position 1 | 8.2 | mm | 0.05 | printed | f_BW in the heading of embodiment 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
