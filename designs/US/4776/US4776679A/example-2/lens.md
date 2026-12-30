# Zoom lens with a shortened rear group of gradient glass, example 2

- lens: US4776679A/example-2
- source: US4776679A
- example: Example 2
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a 35 mm camera. Three lenses of the fixed rear group are made of gradient glass,
which makes the lens short without a curved image field. The table is scaled to a focal length of
100 at the wide end. From Canon.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 |
|---|---|---|---|---|---|---|
| 1 | 100 | 4 | 16.75 | 2.3926 | 47.1435 | 23.2591 |
| 2 | 200 | 4 | not given | 47.5055 | 22.2934 | 2.9962 |
| 3 | 286 | 4 | 6 | 61.0879 | 0.9012 | 10.8061 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 195.068 | 3.76 | 1.80518/25.4 |  |
| 2 | 93.266 | 9.4 | 1.61272/58.7 |  |
| 3 | 58340.891 | 0.14 | air |  |
| 4 | 131.571 | 6.69 | 1.61272/58.7 |  |
| 5 | 221519.437 | d5 | air |  |
| 6 | 714.405 | 2.09 | 1.71300/53.8 |  |
| 7 | 55.496 | 5.88 | air |  |
| 8 | -62.772 | 1.95 | 1.71300/53.8 |  |
| 9 | 62.789 | 4.74 | 1.84666/23.9 |  |
| 10 | -1831.869 | d10 | air |  |
| 11 | 148.046 | 8.08 | 1.51633/64.1 |  |
| 12 | -44.817 | 1.95 | 1.75520/27.5 |  |
| 13 | -79.338 | d13 | air |  |
| 14 | 62.624 | 5.74 | gradient 1 |  |
| 15 | 7841.012 | 0.14 | air |  |
| 16 | 38.557 | 13.28 | gradient 2 |  |
| 17 | -82.341 | 2.09 | 1.92286/20.9 |  |
| 18 | 149.496 | 27.21 | air |  |
| 19 | 137.78 | 5.57 | 1.53256/45.9 |  |
| 20 | -37.47 | 3.16 | air |  |
| 21 | -26.092 | 10.12 | gradient 3 |  |
| 22 | -38.926 | 50.17547 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.53113 | -1.40101E-04 | 5.15986E-08 | 1.44289E-10 |
| 1 | 0.4358 | 1.5416 | -7.60684E-05 | 5.39739E-08 | 4.32743E-10 |
| 2 | 0.5876 | 1.51633 | 1.35945E-04 | -6.07396E-08 | -1.28137E-10 |
| 2 | 0.4358 | 1.52621 | 8.5762E-05 | -7.83396E-08 | -4.10306E-10 |
| 3 | 0.5876 | 1.51633 | 1.51842E-03 | 1.06359E-07 | 2.58554E-10 |
| 3 | 0.4358 | 1.52621 | 1.55218E-03 | 1.25181E-07 | 1.43805E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 200 | mm | 0.8 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 286 | mm | 1.14 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints N0 of the 13th glass at the d line as 1.53633. That is more than its index at the
  g line, 1.52621. Another glass of the table has 1.51633 at the d line and 1.52621 at the g line,
  so 1.51633 is used; the focal lengths then come out right.
- Lengths are for a focal length of 100 at the short end, as in the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
