# Fast video zoom lens with gradient glass, example 20

- lens: US5054898A/example-20
- source: US5054898A
- example: Example 20
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A very fast zoom lens for a video camera, with a zoom range of 5.7. The last lens, which makes the
light meet the camera at right angles, is made of gradient glass, whose index changes with the
distance from the axis. The table is scaled to a focal length of 100 at the wide end. From Canon.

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
| 6 | 971.15 | 11.36 | 1.77250/49.6 |  |
| 7 | 155.806 | 43.84 | air |  |
| 8 | -202.438 | 11.36 | 1.73500/49.8 |  |
| 9 | 213.71 | 36.36 | 1.84666/23.9 |  |
| 10 | -2717.151 | d10 | air |  |
| 11 | -276.943 | 11.36 | 1.69680/55.5 |  |
| 12 | 15112.848 | d12 | air |  |
| 13 | 621.683 | 47.73 | 1.71300/53.8 |  |
| 14 | -310.849 | 2.27 | air |  |
| 15 | infinity | 68.18 | 1.51633/64.1 |  |
| 16 | infinity | 77.84 | air |  |
| 17 | 424.196 | 34.09 | 1.74400/44.7 |  |
| 18 | -4610.598 | 32.5 | air |  |
| 19 | -234.035 | 11.36 | 1.84666/23.9 |  |
| 20 | -833.803 | 1.7 | air |  |
| 21 | 288.535 | 44.32 | 1.69680/55.5 |  |
| 22 | -4401.66 | 129.66 | air |  |
| 23 | 6543 | 91.66 | gradient 1 |  |
| 24 | -468.554 | 22.73 | air |  |
| 25 | infinity | 62.5 | 1.51633/64.1 |  |
| 26 | infinity | 85.89375 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.85 | -6.97515E-06 | 2.84305E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.5 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 280 | mm | 0.5 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 570 | mm | 0.5 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are for a focal length of 100 at the short end, as in the patent.
- Stop: the text says that surfaces 17 to 22 stand just behind a diaphragm, without a distance. So
  surface 17 is taken.
- The table prints no glass between surfaces 15 and 16. Examples 5 and 6 have the same beam
  splitter there with 1.51633/64.1. With it the focal lengths are 100.003, 280.01 and 570.04 mm as
  printed, without it 0.33 % too short, so it is added here.
- The table was read by an AI from the text of the patent and traced before it was taken.
