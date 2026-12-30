# Fast video zoom lens with gradient glass, example 6

- lens: US4842386A/example-6
- source: US4842386A
- example: Example 6
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A very fast zoom lens for a video camera. A thick lens of gradient glass stands at the front of the
imaging group. The plane plates stand for the beam splitter and the filters. The table is scaled to
a focal length of 100 at the wide end. From Canon.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at infinity.
- Stop: surface 17.
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.4358, 0.5876 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 100 | 1.22 | 24.5 | 21.5 | 257.5 | 37.91 |
| 2 | 280 | not given | not given | 196.44 | 60.72 | 59.75 |
| 3 | 570 | 1.39 | 4.5 | 269.14 | 29.3 | 18.47 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1656.78 | 22.73 | 1.80518/25.4 |  |
| 2 | 460.895 | 92.04 | 1.60311/60.7 |  |
| 3 | -1206.452 | 1.7 | air |  |
| 4 | 355.491 | 51.14 | 1.69680/55.5 |  |
| 5 | 1154.93 | d5 | air |  |
| 6 | 971.149 | 11.36 | 1.77250/49.6 |  |
| 7 | 155.806 | 43.84 | air |  |
| 8 | -202.438 | 11.36 | 1.73500/49.8 |  |
| 9 | 213.71 | 36.36 | 1.84666/23.9 |  |
| 10 | -2717.151 | d10 | air |  |
| 11 | -276.943 | 11.36 | 1.69680/55.5 |  |
| 12 | 15112.844 | d12 | air |  |
| 13 | 621.683 | 47.73 | 1.71300/53.8 |  |
| 14 | -310.849 | 2.27 | air |  |
| 15 | infinity | 68.18 | 1.51633/64.1 |  |
| 16 | infinity | 77.84 | air |  |
| 17 | 188.081 | 129.89 | gradient 1 |  |
| 18 | 130.653 | 160.23 | air |  |
| 19 | 436.232 | 12.5 | 1.80518/25.4 |  |
| 20 | 191.471 | 30.68 | air |  |
| 21 | 1800.375 | 34.09 | 1.51633/64.1 |  |
| 22 | -204.201 | 1.14 | air |  |
| 23 | 125.316 | 51.14 | 1.72000/50.2 |  |
| 24 | 1653.314 | 14.77 | air |  |
| 25 | infinity | 62.5 | 1.51633/64.1 |  |
| 26 | infinity | 18.07599 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 | N4 | N5 |
|---|---|---|---|---|---|---|---|
| 1 | 0.5876 | 1.8457 | -5.76408E-06 | 6.72888E-11 | 1.83029E-15 | 6.51016E-20 | 6.69015E-24 |
| 1 | 0.4358 | 1.86557 | -5.45905E-06 | 8.8922E-11 | 8.24188E-16 | 1.50515E-20 | 1.51127E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 280 | mm | 1.12 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 570 | mm | 2.28 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are for a focal length of 100 at the short end, as in the patent.
- Stop: the text puts the gradient lens just behind the diaphragm, without a distance. So its
  front surface is taken.
- The table was read by an AI from the text of the patent and traced before it was taken.
