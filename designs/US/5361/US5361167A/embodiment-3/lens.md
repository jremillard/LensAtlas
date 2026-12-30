# Compact zoom lens with gradient glass, 35 to 105 mm, embodiment 3

- lens: US5361167A/embodiment-3
- source: US5361167A
- example: Embodiment 3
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
| 1 | 36.2 | 4.5 | 30.9 | 1.349 | 19.754 | 6.99767 |
| 2 | 60.5 | not given | not given | 6.162 | 8.789 | 31.2074 |
| 3 | 101.1 | 6.5 | 12.1 | 11.259 | 1.125 | 68.2319 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 479.0916 | 0.906 | 1.85026/32.28 |  |
| 2 | 62.8896 | 0.12 | air |  |
| 3 | 24.5476 | 3.0039 | 1.61700/62.79 |  |
| 4 | -142.696 | d4 | air |  |
| 5 | -20.2579 | 8.633 | gradient 1 |  |
| 6 | -123.3366 | 0.5113 | air |  |
| 7 | infinity | 1.6204 | air | stop |
| 8 | 65.525 | 5.3893 | gradient 2 |  |
| 9 | -25.6373 | d9 | air |  |
| 10 | -24.6203 | 3.4433 | 1.80518/25.43 |  |
| 11 | -18.4364 | 2.3876 | air |  |
| 12 | -18.3338 | 1.7003 | 1.77250/49.66 |  |
| 13 | -7442.4481 | d13 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.7725 | -1.163E-04 | -2.3605E-07 |
| 1 | 0.4861 | 1.78336 | -1.3955E-04 | -7.0815E-08 |
| 1 | 0.6563 | 1.7678 | -1.0633E-04 | -3.0687E-07 |
| 2 | 0.5876 | 1.60729 | -9.3189E-04 | -2.0954E-06 |
| 2 | 0.4861 | 1.61441 | -9.0083E-04 | -1.9732E-06 |
| 2 | 0.6563 | 1.60418 | -9.4521E-04 | -2.1478E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 60.5 | mm | 0.242 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 101.1 | mm | 0.404 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints N2 of the second gradient at the d line as -0.02954 x 10^-5. The line below
  repeats it as -0.20954 x 10^-5, which fits the values at the C and F lines, and this is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
