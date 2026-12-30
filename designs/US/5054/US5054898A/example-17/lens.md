# Zoom lens with gradient glass, example 17

- lens: US5054898A/example-17
- source: US5054898A
- example: Example 17
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a 35 mm camera. Three lenses of the rear group are made of gradient glass, whose
index changes with the distance from the axis or along it. The table is scaled to a focal length of
100 at the wide end. From Canon.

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
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.4358, 0.5876 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d21 |
|---|---|---|---|---|---|---|
| 1 | 100 | 3.5 | 22.6 | 22.0364 | 65.1068 | 67.8508 |
| 2 | 194.4 | not given | not given | 58.5429 | 28.6001 | 106.197 |
| 3 | 372.8 | 5.6 | 6.4 | 85.8519 | 1.2913 | 166.186 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1058.434 | 3.85 | 1.85026/32.3 |  |
| 2 | 122.067 | 14.43 | air |  |
| 3 | 125.946 | 16.34 | 1.62280/57.0 |  |
| 4 | -259.136 | 0.19 | air |  |
| 5 | 143.675 | 7.69 | 1.61800/63.4 |  |
| 6 | 229.377 | d6 | air |  |
| 7 | -1224.578 | 2.69 | 1.77250/49.6 |  |
| 8 | 93.564 | 6.73 | 1.81600/46.6 |  |
| 9 | 326.617 | 4.31 | air |  |
| 10 | -88.314 | 2.69 | 1.75500/52.3 |  |
| 11 | 66.774 | 7.31 | 1.92286/20.9 |  |
| 12 | 199.593 | d12 | air |  |
| 13 | 333.749 | 12.74 | gradient 1 |  |
| 14 | -111.406 | 0.29 | air |  |
| 15 | 61.268 | 18.7 | gradient 2 |  |
| 16 | -165.159 | 2.88 | 1.72151/29.2 |  |
| 17 | 938.81 | 33.66 | air |  |
| 18 | 1032.632 | 14.37 | gradient 3 |  |
| 19 | -166.128 | 13.92 | air |  |
| 20 | -52.817 | 3.85 | 1.56138/45.2 |  |
| 21 | -95.834 | d21 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 | N4 |
|---|---|---|---|---|---|---|
| 1 | 0.5876 | 1.60311 | 7.6148E-05 | 3.64339E-08 | 1.13664E-11 | 2.01629E-14 |
| 1 | 0.4358 | 1.61539 | 7.80412E-05 | 4.02673E-08 | 9.94466E-12 | 1.94464E-14 |
| 3 | 0.5876 | 1.51633 | 1.14579E-04 | 7.12662E-08 | 1.95323E-11 | 4.01543E-14 |
| 3 | 0.4358 | 1.52621 | 1.12782E-04 | 6.11202E-08 | 3.59398E-11 | 4.75155E-14 |

| gradient | wavelength (um) | term | value |
|---|---|---|---|
| 2 | 0.5876 | N00 | 1.60311 |
| 2 | 0.5876 | N01 | -1.42736E-03 |
| 2 | 0.5876 | N02 | 1.57548E-05 |
| 2 | 0.5876 | N03 | -1.91731E-06 |
| 2 | 0.4358 | N00 | 1.61539 |
| 2 | 0.4358 | N01 | -1.26507E-03 |
| 2 | 0.4358 | N02 | -1.43911E-04 |
| 2 | 0.4358 | N03 | -6.46575E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 194.4 | mm | 0.778 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 372.8 | mm | 1.49 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are for a focal length of 100 at the short end, as in the patent.
- For the lens graded along the axis the distance counts from its front vertex, as in the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
