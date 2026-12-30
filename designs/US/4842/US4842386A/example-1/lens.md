# Zoom lens with gradient glass in the moving groups, example 1

- lens: US4842386A/example-1
- source: US4842386A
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

A zoom lens for a 35 mm camera. Its front group is a single lens of gradient glass, where usual zoom
lenses have three. The table is scaled to a focal length of 100 at the wide end. From Canon.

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

| position | focal length | F-number | half field (deg) | d2 | d7 | d10 |
|---|---|---|---|---|---|---|
| 1 | 100 | 4 | 16.85 | 3.5538 | 46.7806 | 24.5758 |
| 2 | 200 | 4 | not given | 48.655 | 21.937 | 4.3182 |
| 3 | 286 | 4 | 6.05 | 62.2338 | 0.5503 | 12.1261 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 113.846 | 12.65 | gradient 1 |  |
| 2 | -297.528 | d2 | air |  |
| 3 | -304.656 | 2.09 | 1.71300/53.8 |  |
| 4 | 68.065 | 6.5 | air |  |
| 5 | -95.975 | 2.09 | 1.72000/50.2 |  |
| 6 | 49.3 | 4.73 | 1.84666/23.9 |  |
| 7 | 329.983 | d7 | air |  |
| 8 | 140.022 | 8.08 | 1.50977/62.1 |  |
| 9 | -44.591 | 2.09 | 1.75520/27.5 |  |
| 10 | -79.152 | d10 | air |  |
| 11 | 50.796 | 6.27 | 1.61272/58.7 |  |
| 12 | 1452.507 | 3.4 | air |  |
| 13 | -297.076 | 2.78 | 1.80518/25.4 |  |
| 14 | 748.143 | 65.71 | air |  |
| 15 | -27.591 | 2.78 | 1.80610/40.9 |  |
| 16 | -61.394 | 0.28 | air |  |
| 17 | 256.247 | 5.01 | 1.59551/39.2 |  |
| 18 | -75.128 | 58.12806 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 | N4 |
|---|---|---|---|---|---|---|
| 1 | 0.5876 | 1.53113 | -1.00768E-05 | -4.05391E-10 | 3.24621E-13 | 6.74961E-18 |
| 1 | 0.4358 | 1.5416 | -5.10666E-06 | 2.91498E-09 | -1.87763E-12 | 4.16037E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.7 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 200 | mm | 0.7 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 286 | mm | 0.7 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal lengths calculated from the table are 0.63 % shorter than the printed ones at all three
  positions, and the image stays at the same place. One of the numbers of the last group is probably
  misprinted. Several changes of one digit would explain it, so nothing is changed.
- Lengths are for a focal length of 100 at the short end, as in the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
