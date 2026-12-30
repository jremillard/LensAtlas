# Zoom lens with gradient glass in the moving groups, example 5

- lens: US4842386A/example-5
- source: US4842386A
- example: Example 5
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle zoom lens for a 35 mm camera. Two positive lenses behind the stop are made of gradient
glass. The table is scaled to a focal length of 100 at the wide end. From Canon.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.4358, 0.5876 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 |
|---|---|---|---|---|---|---|
| 1 | 100 | 3.5 | 31 | 2.92 | 52.25 | 11.11 |
| 2 | 167 | not given | not given | 32.18 | 30.63 | 32.74 |
| 3 | 283 | 4.7 | 12 | 55.18 | 6.77 | 56.59 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 329.775 | 6.94 | 1.80518/25.4 |  |
| 2 | 137.307 | 25 | 1.60311/60.7 |  |
| 3 | -2316.906 | 0.33 | air |  |
| 4 | 127.715 | 16.11 | 1.69680/55.5 |  |
| 5 | 589.863 | d5 | air |  |
| 6 | 349.552 | 3.33 | 1.88300/40.8 |  |
| 7 | 49.444 | 13.33 | air |  |
| 8 | -147.683 | 3.06 | 1.88300/40.8 |  |
| 9 | 179.196 | 5.14 | air |  |
| 10 | 96.122 | 13.33 | 1.84666/23.9 |  |
| 11 | -88.957 | 3.71 | air |  |
| 12 | -68.016 | 3.06 | 1.83400/37.2 |  |
| 13 | -955.505 | d13 | air |  |
| 14 | 83.717 | 26.71 | gradient 1 |  |
| 15 | -156.91 | 7.8 | air |  |
| 16 | 11044.891 | 16.47 | 1.84666/23.9 |  |
| 17 | 56.388 | 5.28 | air |  |
| 18 | -455.82 | 6.94 | gradient 2 |  |
| 19 | -69.67 | d19 | air |  |
| 20 | -95.749 | 3.33 | 1.77250/49.6 |  |
| 21 | 282.765 | 8.06 | 1.51633/64.1 |  |
| 22 | -169.58 | 6.53 | air |  |
| 23 | 227.054 | 15 | 1.51742/52.4 |  |
| 24 | -115.07 | 111.403 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 | N4 |
|---|---|---|---|---|---|---|
| 1 | 0.5876 | 1.60342 | -1.43316E-04 | -2.49536E-08 | -8.04703E-12 | -6.64964E-15 |
| 1 | 0.4358 | 1.62382 | -1.43595E-04 | -2.82066E-08 | 5.33417E-12 | -1.80972E-14 |
| 2 | 0.5876 | 1.50137 | 2.16886E-05 | -3.6078E-09 | 7.16738E-12 | -2.03457E-14 |
| 2 | 0.4358 | 1.5125 | 1.85615E-05 | 6.03319E-08 | -3.72674E-10 | 6.14045E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 167 | mm | 0.668 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 283 | mm | 1.13 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Table 5-3 calls the tenth gradient "N10(xh)". Table 5-1 has N10(h), and with it the focal lengths
  come out right.
- Lengths are for a focal length of 100 at the short end, as in the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
