# Compact zoom lens with gradient glass, 35 to 105 mm, embodiment 2

- lens: US5361167A/embodiment-2
- source: US5361167A
- example: Embodiment 2
- type: zoom lens
- elements: 7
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
- Stop: surface 7.
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d15 |
|---|---|---|---|---|---|---|
| 1 | 36.2 | 4.5 | 30.9 | 1.55 | 17.058 | 6.99977 |
| 2 | 60.5 | not given | not given | 5.369 | 7.688 | 29.3074 |
| 3 | 101.2 | 6.5 | 11.9 | 9.355 | 1.2 | 64.1071 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 211.6243 | 1 | 1.83400/37.16 |  |
| 2 | 46.8544 | 0.12 | air |  |
| 3 | 22.069 | 3.2057 | 1.61700/62.79 |  |
| 4 | -116.7022 | d4 | air |  |
| 5 | -17.8856 | 7.6485 | gradient 1 |  |
| 6 | -388.0124 | 0.8632 | air |  |
| 7 | infinity | 0.8967 | air | stop |
| 8 | 57.8611 | 3.7235 | gradient 2 |  |
| 9 | -17.2617 | d9 | air |  |
| 10 | -88.8573 | 3.0258 | 1.76182/26.55 |  |
| 11 | -37.2598 | 0.1572 | air |  |
| 12 | -63.3184 | 1.0017 | 1.69680/56.49 |  |
| 13 | 88.8136 | 4.8 | air |  |
| 14 | -21.9171 | 1.0011 | 1.72916/54.68 |  |
| 15 | -104.0855 | d15 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.7725 | -1.5036E-04 | 1.7762E-06 |
| 1 | 0.4861 | 1.78336 | -1.6458E-04 | 2.087E-06 |
| 1 | 0.6563 | 1.7678 | -1.4426E-04 | 1.643E-06 |
| 2 | 0.5876 | 1.60729 | -5.7582E-04 | -3.1558E-07 |
| 2 | 0.4861 | 1.61441 | -5.4223E-04 | -2.5061E-07 |
| 2 | 0.6563 | 1.60418 | -5.9022E-04 | -3.4343E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 60.5 | mm | 0.242 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 101.2 | mm | 0.405 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
