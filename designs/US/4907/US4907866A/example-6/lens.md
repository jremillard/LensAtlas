# Wide-angle zoom lens with gradient glass, first group negative, example 6

- lens: US4907866A/example-6
- source: US4907866A
- example: Example 6
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a 35 mm camera that starts at a wide angle. The front group is negative, the next
one positive, and their distance shrinks for long focal lengths. Two lenses are made of gradient
glass, whose index changes with the distance from the axis or along it. This saves lenses. The table
is scaled to a focal length of 100 at the wide end. From Canon.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index of the gradients with a column N0: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance
  from the axis. It does not change along the axis.
- Index of the gradients with the columns term and value: n(r, z) = sum of N_ij r^i z^j. The term
  N20 is the coefficient of r², N01 the one of z. r is the distance from the axis, z is measured
  from the vertex of the surface where the glass begins, positive to the right.

## System

- Object at infinity.
- Stop: surface 14.
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.4358, 0.5876 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d13 | d18 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 100 | 4 | 36.85 | 137.43 | 5.36 | 40.61 | 186.53 |
| 2 | 172 | 4 | not given | 52.11 | 27.15 | 25.28 | 211.382 |
| 3 | 290 | 4 | 14.5 | 8.27 | 53.84 | 5.81 | 254.831 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1189.52 | 14.55 | 1.51112/60.5 |  |
| 2 | -1836.55 | 0.69 | air |  |
| 3 | 371.24 | 5.54 | 1.71300/53.8 |  |
| 4 | 98.64 | 25.98 | air |  |
| 5 | 30639.98 | 4.5 | 1.71300/53.8 |  |
| 6 | 151.14 | 6.93 | air |  |
| 7 | 129.17 | 12.82 | 1.80518/25.4 |  |
| 8 | 217.96 | d8 | air |  |
| 9 | 155.05 | 4.16 | 1.80518/25.4 |  |
| 10 | 81.38 | 22.51 | 1.62299/58.2 |  |
| 11 | -296.65 | 0.69 | air |  |
| 12 | 120.67 | 13.85 | 1.62299/58.2 |  |
| 13 | 2012.36 | d13 | air |  |
| 14 | infinity | 3.46 | air | stop |
| 15 | infinity | 16.03 | gradient 1 |  |
| 16 | infinity | 10.26 | air |  |
| 17 | -102.15 | 3.46 | 1.61800/63.4 |  |
| 18 | 143.62 | d18 | air |  |
| 19 | 417.39 | 4.16 | 1.80518/25.4 |  |
| 20 | 92.33 | 15.59 | 1.51633/64.1 |  |
| 21 | -207.27 | 0.69 | air |  |
| 22 | 767.88 | 12.12 | gradient 2 |  |
| 23 | -135.71 | d23 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.62 | 3.6445E-05 | -7.4366E-09 | 3.68304E-13 |
| 1 | 0.4358 | 1.64209 | 3.25036E-05 | -9.37109E-09 | 6.67792E-13 |

| gradient | wavelength (um) | term | value |
|---|---|---|---|
| 2 | 0.5876 | N00 | 1.81554 |
| 2 | 0.5876 | N01 | -1.3849E-02 |
| 2 | 0.5876 | N02 | 5.39781E-04 |
| 2 | 0.4358 | N00 | 1.83867 |
| 2 | 0.4358 | N01 | -1.54723E-02 |
| 2 | 0.4358 | N02 | 6.18003E-04 |
| 2 | 0.4358 | N03 | 9E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 172 | mm | 0.688 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 290 | mm | 1.16 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are for a focal length of 100 at the short end, as in the patent.
- For the lens graded along the axis the distance counts from its front vertex, as in the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
