# Compact zoom lens with gradient glass, 35 to 105 mm, embodiment 1

- lens: US5361167A/embodiment-1
- source: US5361167A
- example: Embodiment 1
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A compact zoom lens for a 35 mm camera with a zoom range of three. The groups are positive, positive
and negative, and one or two lenses are made of gradient glass, so eight lenses or fewer do the work
of eleven. From Olympus.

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

| position | focal length | F-number | half field (deg) | d4 | d11 | d17 |
|---|---|---|---|---|---|---|
| 1 | 36.2 | 4.5 | 31.4 | 1.501 | 16.147 | 6.99951 |
| 2 | 60.5 | not given | not given | 6.09 | 7.174 | 28.9418 |
| 3 | 101.1 | 6.5 | 11.9 | 9.989 | 1.104 | 64.0892 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -82.8124 | 1 | 1.83400/37.16 |  |
| 2 | 142.5629 | 0.12 | air |  |
| 3 | 28.1579 | 3.12 | 1.65160/58.52 |  |
| 4 | -71.3782 | d4 | air |  |
| 5 | -20.6631 | 1.7665 | 1.77250/49.66 |  |
| 6 | -185.0591 | 0.5056 | air |  |
| 7 | 123.4202 | 5.161 | 1.84666/23.78 |  |
| 8 | -254.9242 | 0.5079 | air |  |
| 9 | infinity | 2.9876 | air | stop |
| 10 | 79.1022 | 6.019 | gradient 1 |  |
| 11 | -24.4531 | d11 | air |  |
| 12 | -89.5236 | 2.3072 | 1.80518/25.43 |  |
| 13 | -37.1796 | 0.15 | air |  |
| 14 | -58.1985 | 1.0017 | 1.69680/56.49 |  |
| 15 | 64.5623 | 4.5021 | air |  |
| 16 | -23.3155 | 1.0011 | 1.72916/54.68 |  |
| 17 | -92.8175 | d17 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.60729 | -7.0698E-04 | -3.6536E-07 |
| 1 | 0.4861 | 1.61448 | -6.875E-04 | -1.6863E-07 |
| 1 | 0.6563 | 1.60425 | -7.1533E-04 | -4.4967E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 60.5 | mm | 0.242 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 101.1 | mm | 0.404 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
