# Compact zoom lens with gradient glass, 35 to 105 mm, embodiment 6

- lens: US5361167A/embodiment-6
- source: US5361167A
- example: Embodiment 6
- type: zoom lens
- elements: 6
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

| position | focal length | F-number | half field (deg) | d4 | d6 | d9 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 36.2 | 4.5 | 30.9 | 1.349 | 1 | 18.835 | 6.99804 |
| 2 | 60.5 | not given | not given | 5.843 | 0.8 | 8.672 | 30.0493 |
| 3 | 101.1 | 6.5 | 12.1 | 11.484 | 0.5 | 1.121 | 64.317 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4346.0327 | 1 | 1.85026/32.28 |  |
| 2 | 62.3955 | 0.12 | air |  |
| 3 | 20.5429 | 2.9203 | 1.69680/56.49 |  |
| 4 | -1500.3464 | d4 | air |  |
| 5 | -18.6204 | 1.6757 | gradient 1 |  |
| 6 | -51.5666 | d6 | air |  |
| 7 | infinity | 1.8565 | air | stop |
| 8 | 11621.8599 | 6.1924 | gradient 2 |  |
| 9 | -19.4997 | d9 | air |  |
| 10 | -17.0949 | 2.3098 | 1.84666/23.78 |  |
| 11 | -15.9798 | 1.3292 | air |  |
| 12 | -18.8436 | 1.4123 | 1.69680/56.49 |  |
| 13 | 6132.4348 | d13 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.7859 | 2.0349E-04 | 2.3521E-08 |
| 1 | 0.4861 | 1.79837 | 1.8248E-04 | 2.5873E-07 |
| 1 | 0.6563 | 1.78059 | 2.1249E-04 | -7.7283E-08 |
| 2 | 0.5876 | 1.60729 | -9.0307E-04 | -7.1089E-07 |
| 2 | 0.4861 | 1.61441 | -9.0301E-04 | -5.6453E-07 |
| 2 | 0.6563 | 1.60418 | -9.031E-04 | -7.7362E-07 |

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
