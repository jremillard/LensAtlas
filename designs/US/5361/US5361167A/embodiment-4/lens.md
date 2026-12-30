# Compact zoom lens with gradient glass, 35 to 105 mm, embodiment 4

- lens: US5361167A/embodiment-4
- source: US5361167A
- example: Embodiment 4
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

| position | focal length | F-number | half field (deg) | d4 | d9 | d13 |
|---|---|---|---|---|---|---|
| 1 | 36.2 | 4.5 | 30.9 | 1.349 | 20.218 | 6.99795 |
| 2 | 60.5 | not given | not given | 6.469 | 9.083 | 31.2918 |
| 3 | 101.1 | 6.5 | 12.1 | 11.685 | 1.125 | 68.505 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1911.4184 | 1 | 1.85026/32.28 |  |
| 2 | 60.9501 | 0.12 | air |  |
| 3 | 22.7908 | 2.9203 | 1.69680/56.49 |  |
| 4 | -213.5384 | d4 | air |  |
| 5 | -19.1242 | 2.4422 | gradient 1 |  |
| 6 | -96.2459 | 0.7132 | air |  |
| 7 | infinity | 1.9319 | air | stop |
| 8 | 188.2584 | 6.4054 | gradient 2 |  |
| 9 | -18.7161 | d9 | air |  |
| 10 | -18.0399 | 2.5828 | 1.84666/23.78 |  |
| 11 | -16.1038 | 1.7151 | air |  |
| 12 | -18.6077 | 1.4123 | 1.69680/56.49 |  |
| 13 | -1033.1754 | d13 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.7859 | 2.0685E-04 | 1.2458E-06 |
| 1 | 0.4861 | 1.79837 | 1.3445E-04 | 1.8687E-06 |
| 1 | 0.6563 | 1.78059 | 2.3788E-04 | 9.7884E-07 |
| 2 | 0.5876 | 1.60729 | -8.8234E-04 | -1.4584E-06 |
| 2 | 0.4861 | 1.61441 | -8.6154E-04 | -1.2315E-06 |
| 2 | 0.6563 | 1.60418 | -8.9125E-04 | -1.5556E-06 |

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
