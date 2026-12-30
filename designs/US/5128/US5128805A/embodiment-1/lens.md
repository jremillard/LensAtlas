# Zoom lens with a gradient-glass lens in the moving negative group, embodiment 1

- lens: US5128805A/embodiment-1
- source: US5128805A
- example: Embodiment 1
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a 35 mm camera with a zoom range of 3.6. The negative lens group that changes the
focal length has a concave lens of gradient glass whose index falls with the distance from the axis.
From Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at infinity.
- Stop: surface 20.
- Aperture: see the table.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d13 | d20 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 36.2 | 3.55 | 30.8 | 2.023 | 22.811 | 9.29 | 46.5338 |
| 2 | 85.09 | not given | not given | 17.675 | 9.36 | 3.56 | 66.0929 |
| 3 | 130.28 | 4.8 | 9.4 | 24.575 | 2.839 | 2.48 | 72.8293 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2.7 | 1.51633/64.15 |  |
| 2 | infinity | 0.7 | air |  |
| 3 | 181.288 | 2.31 | 1.80518/25.43 |  |
| 4 | 45.505 | 7.05 | 1.54771/62.83 |  |
| 5 | -369.378 | 0.1 | air |  |
| 6 | 47.657 | 4.59 | 1.78590/44.18 |  |
| 7 | 423.326 | d7 | air |  |
| 8 | -634.739 | 1.84 | 1.80400/46.57 |  |
| 9 | 16.525 | 4.33 | air |  |
| 10 | 20.694 | 2.47 | 1.59270/35.29 |  |
| 11 | 51.601 | 2.55 | air |  |
| 12 | -66.5 | 1.65 | gradient 1 |  |
| 13 | 55.212 | d13 | air |  |
| 14 | 41.073 | 4.34 | 1.58913/60.97 |  |
| 15 | -43.655 | 0.1 | air |  |
| 16 | 41.556 | 3.34 | 1.53172/48.90 |  |
| 17 | 465.114 | 2.09 | air |  |
| 18 | -39 | 1 | 1.80518/25.43 |  |
| 19 | 495.875 | 1.4 | air |  |
| 20 | infinity | d20 | air | stop |
| 21 | 37.731 | 8.48 | 1.58913/60.97 |  |
| 22 | -37.731 | 5.07 | air |  |
| 23 | -25.396 | 1 | 1.80440/39.58 |  |
| 24 | 41.2 | 2.16 | air |  |
| 25 | -239.74 | 3.2 | 1.57501/41.49 |  |
| 26 | -29.495 | 0.1 | air |  |
| 27 | 66.899 | 3.47 | 1.51821/65.04 |  |
| 28 | -95.257 | d28 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 |
|---|---|---|---|
| 1 | 0.5876 | 1.6485 | -4.2366E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 85.09 | mm | 0.34 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 130.28 | mm | 0.521 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
