# Compact zoom lens with gradient glass, 35 to 105 mm, embodiment 5

- lens: US5361167A/embodiment-5
- source: US5361167A
- example: Embodiment 5
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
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
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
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
| 1 | 36.2 | 4.5 | 30.9 | 1.349 | 15.32 | 7.00091 |
| 2 | 60.5 | not given | not given | 7.157 | 7.051 | 26.7195 |
| 3 | 101.1 | 6.5 | 12.1 | 11.821 | 1.125 | 57.9927 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 943.2571 | 0.906 | 1.84666/23.78 |  |
| 2 | 74.9401 | 0.12 | air |  |
| 3 | 19.6655 | 3.0039 | 1.69680/56.49 |  |
| 4 | 106.6352 | d4 | air |  |
| 5 | -33.6973 | 4.9412 | gradient 1 |  |
| 6 | -541.0911 | 0.5113 | air |  |
| 7 | infinity | 1.9941 | air | stop |
| 8 | 159.804 | 6.8298 | gradient 2 |  |
| 9 | -19.9268 | d9 | air |  |
| 10 | -18.109 | 3.746 | 1.84666/23.78 | asphere |
| 11 | -17.3972 | 2.243 | air |  |
| 12 | -15.2734 | 1.5387 | 1.69680/56.49 |  |
| 13 | -148.0065 | d13 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | 2.0309E-05 | 1.2986E-07 | -1.155E-09 | 6.9082E-12 |

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.7859 | 2.0939E-04 | 5.5808E-06 |
| 1 | 0.4861 | 1.79837 | 1.6912E-04 | 5.7843E-06 |
| 1 | 0.6563 | 1.78059 | 2.2665E-04 | 5.4936E-06 |
| 2 | 0.5876 | 1.60729 | -7.5272E-04 | -2.3447E-06 |
| 2 | 0.4861 | 1.61441 | -7.3349E-04 | -2.1315E-06 |
| 2 | 0.6563 | 1.60418 | -7.6096E-04 | -2.4361E-06 |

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
