# Zoom lens with a shortened rear group of gradient glass, example 1

- lens: US4776679A/example-1
- source: US4776679A
- example: Example 1
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a 35 mm camera. The moving negative group is a single lens of gradient glass, where
usual zoom lenses have three. The table is scaled to a focal length of 100 at the wide end. From
Canon.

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

| position | focal length | F-number | half field (deg) | d5 | d7 | d10 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 100 | 4 | 17.17 | 2.7787 | 51.0469 | 23.2531 | 52.8474 |
| 2 | 200 | 4 | not given | 47.8801 | 26.2032 | 2.9954 | 52.8043 |
| 3 | 304.5 | 4 | 5.8 | 63.3781 | 0.2132 | 13.4873 | 52.7479 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 210.378 | 3.9 | 1.80518/25.4 |  |
| 2 | 95.402 | 9.4 | 1.61272/58.7 |  |
| 3 | -4243.836 | 0.14 | air |  |
| 4 | 135.346 | 6.68 | 1.61272/58.7 |  |
| 5 | -2643.187 | d5 | air |  |
| 6 | -279.005 | 10.53 | gradient 1 |  |
| 7 | 258.188 | d7 | air |  |
| 8 | 133.47 | 8.08 | 1.51633/64.1 |  |
| 9 | -46.653 | 2.09 | 1.75520/27.5 |  |
| 10 | -84.501 | d10 | air |  |
| 11 | 49.541 | 6.27 | 1.71300/55.2 |  |
| 12 | 1079.685 | 1.11 | air |  |
| 13 | -380.726 | 2.78 | 1.80518/25.4 |  |
| 14 | 271.435 | 64.41 | air |  |
| 15 | -25.406 | 2.78 | 1.76200/40.1 |  |
| 16 | -72.472 | 0.28 | air |  |
| 17 | 227.126 | 5.01 | 1.59551/30.5 |  |
| 18 | -75.129 | d18 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.47069 | 8.0759E-04 | -3.1382E-07 | 8.9457E-11 |
| 1 | 0.4358 | 1.47925 | 8.0465E-04 | -3.1744E-07 | 9.5646E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 200 | mm | 0.8 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 304.5 | mm | 1.22 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are for a focal length of 100 at the short end, as in the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
