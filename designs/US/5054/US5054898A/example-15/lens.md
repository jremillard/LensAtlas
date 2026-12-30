# Zoom lens with gradient glass, example 15

- lens: US5054898A/example-15
- source: US5054898A
- example: Example 15
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a 35 mm camera. Both lenses of the moving negative group are made of gradient glass,
whose index changes with the distance from the axis or along it. The table is scaled to a focal
length of 100 at the wide end. From Canon.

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

| position | focal length | F-number | half field (deg) | d5 | d9 | d12 |
|---|---|---|---|---|---|---|
| 1 | 100 | 4 | 16.835 | 4.387 | 48.013 | 24.5757 |
| 2 | 200 | 4 | not given | 49.4858 | 23.1695 | 4.3181 |
| 3 | 287 | 4 | 6.02 | 63.1746 | 1.5341 | 12.2647 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 228.502 | 3.9 | 1.80518/25.4 |  |
| 2 | 90.007 | 9.4 | 1.60729/49.2 |  |
| 3 | -10306.648 | 0.14 | air |  |
| 4 | 123.678 | 6.68 | 1.61272/58.7 |  |
| 5 | -1662.22 | d5 | air |  |
| 6 | -230.071 | 0.59 | gradient 1 |  |
| 7 | 62.136 | 5.93 | air |  |
| 8 | -74.113 | 3.75 | gradient 2 |  |
| 9 | -546.761 | d9 | air |  |
| 10 | 154.25 | 8.08 | 1.51602/56.8 |  |
| 11 | -43.449 | 2.09 | 1.80518/25.4 |  |
| 12 | -73.43 | d12 | air |  |
| 13 | 48.29 | 6.27 | 1.56873/63.1 |  |
| 14 | 2417.594 | 1.49 | air |  |
| 15 | -278.859 | 2.78 | 1.80518/25.4 |  |
| 16 | 2007.458 | 65.36 | air |  |
| 17 | -27.619 | 2.78 | 1.78590/44.2 |  |
| 18 | -53.574 | 0.28 | air |  |
| 19 | 374.786 | 5.01 | 1.59551/39.2 |  |
| 20 | -104.778 | 59.36186 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 | N4 |
|---|---|---|---|---|---|---|
| 2 | 0.5876 | 1.62299 | 1.28144E-04 | -2.3573E-07 | 2.63243E-10 | -1.35098E-13 |
| 2 | 0.4358 | 1.6363 | 7.53926E-05 | -1.88135E-07 | 2.03422E-10 | -1.78045E-13 |

| gradient | wavelength (um) | term | value |
|---|---|---|---|
| 1 | 0.5876 | N00 | 1.60311 |
| 1 | 0.5876 | N01 | -3.3701E-03 |
| 1 | 0.5876 | N02 | 5.76898E-04 |
| 1 | 0.5876 | N03 | -2.32204E-04 |
| 1 | 0.4358 | N00 | 1.61539 |
| 1 | 0.4358 | N01 | -2.36139E-03 |
| 1 | 0.4358 | N02 | 1.07564E-03 |
| 1 | 0.4358 | N03 | -1.08051E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 200 | mm | 0.8 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 287 | mm | 1.15 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the radius of surface 4 as 23.678. With 123.678 all three focal lengths come out
  within 0.01 %, so this is used.
- Lengths are for a focal length of 100 at the short end, as in the patent.
- For the lens graded along the axis the distance counts from its front vertex, as in the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
