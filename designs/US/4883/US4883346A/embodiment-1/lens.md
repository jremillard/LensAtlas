# Zoom lens for compact cameras with gradient glass, embodiment 1

- lens: US4883346A/embodiment-1
- source: US4883346A
- example: Embodiment 1
- type: zoom lens
- elements: 5
- surfaces: sphere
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
| 1 | 35 | 4.5 | 12.413 | 8.20051 |
| 2 | 70 | 5.6 | 2.193 | 41.9474 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.6371 | 1.4136 | 1.75500/52.33 |  |
| 2 | 17.5563 | 1.9602 | air |  |
| 3 | -35.7904 | 1.7107 | gradient 1 |  |
| 4 | -107.7855 | 3.616 | air |  |
| 5 | -84.9918 | 2.8711 | 1.62299/58.14 |  |
| 6 | -13.9349 | 0.1406 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -236.7698 | 2.4999 | gradient 2 |  |
| 9 | -23.1994 | 4.1587 | air |  |
| 10 | -11.3376 | 1.016 | gradient 3 |  |
| 11 | -71.3085 | d11 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.80518 | -4.0021E-04 | 4.4494E-05 |
| 1 | 0.4861 | 1.82757 | -3.3836E-04 | 4.5197E-05 |
| 1 | 0.6563 | 1.79591 | -4.2672E-04 | 4.4193E-05 |
| 2 | 0.5876 | 1.74077 | 2.5416E-03 | 7.4311E-06 |
| 2 | 0.4861 | 1.75974 | 2.598E-03 | 7.9184E-06 |
| 2 | 0.6563 | 1.73308 | 2.5174E-03 | 7.2223E-06 |
| 3 | 0.5876 | 1.7725 | 3.4266E-04 | -2.621E-06 |
| 3 | 0.4861 | 1.78336 | 3.8014E-04 | -2.8151E-06 |
| 3 | 0.6563 | 1.7678 | 3.266E-04 | -2.5378E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35 | mm | 0.14 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | table of the variable spaces |
| bf_1 | back focal length | position 1 | 8.2 | mm | 0.05 | printed | f_BW in the heading of embodiment 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
