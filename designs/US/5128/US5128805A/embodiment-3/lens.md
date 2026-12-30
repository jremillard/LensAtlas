# Zoom lens with a gradient-glass lens in the moving negative group, embodiment 3

- lens: US5128805A/embodiment-3
- source: US5128805A
- example: Embodiment 3
- type: zoom lens
- elements: 15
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
- Stop: surface 21.
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d14 | d21 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 36.22 | 3.55 | 30.8 | 1.196 | 23.024 | 9.29 | 47.2626 |
| 2 | 85.09 | not given | not given | 16.984 | 9.624 | 3.56 | 66.6718 |
| 3 | 130.28 | 4.8 | 9.4 | 24.124 | 3.077 | 2.48 | 72.6066 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2.7 | 1.51633/64.15 |  |
| 2 | infinity | 0.7 | air |  |
| 3 | 181.2877 | 2.31 | 1.80518/25.43 |  |
| 4 | 45.5049 | 7.05 | 1.54771/62.83 |  |
| 5 | -369.3774 | 0.1 | air |  |
| 6 | 47.657 | 4.59 | 1.78590/44.18 |  |
| 7 | 423.3253 | d7 | air |  |
| 8 | 221.3673 | 1.3 | 1.69680/56.49 |  |
| 9 | 18.0769 | 4.38 | air |  |
| 10 | -900.7936 | 1.12 | 1.72916/54.68 |  |
| 11 | 21.7725 | 3.42 | 1.84666/23.78 |  |
| 12 | -356.4974 | 1.9 | air |  |
| 13 | -24.7876 | 1.19 | gradient 1 |  |
| 14 | -203.7063 | d14 | air |  |
| 15 | 40.0729 | 4.34 | 1.58913/60.97 |  |
| 16 | -43.6549 | 0.1 | air |  |
| 17 | 41.0559 | 3.34 | 1.53172/48.90 |  |
| 18 | 465.1132 | 2.09 | air |  |
| 19 | -36.9759 | 1 | 1.80518/25.43 |  |
| 20 | 495.8741 | 1.4 | air |  |
| 21 | infinity | d21 | air | stop |
| 22 | 37.7309 | 8.48 | 1.58913/60.97 |  |
| 23 | -37.7309 | 5.07 | air |  |
| 24 | -25.396 | 1 | 1.80440/39.58 |  |
| 25 | 41.1999 | 2.16 | air |  |
| 26 | -239.7396 | 3.2 | 1.57501/41.49 |  |
| 27 | -28.495 | 0.1 | air |  |
| 28 | 66.8989 | 3.47 | 1.51821/65.04 |  |
| 29 | -95.2568 | d29 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.67 | -3.9741E-04 | -1.9073E-08 |
| 1 | 0.4861 | 1.68375 | -4.1868E-04 | -1.8915E-08 |
| 1 | 0.6563 | 1.66411 | -3.8829E-04 | -1.9141E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.22 | mm | 0.145 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 85.09 | mm | 0.34 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 130.28 | mm | 0.521 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
