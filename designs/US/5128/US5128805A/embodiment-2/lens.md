# Zoom lens with a gradient-glass lens in the moving negative group, embodiment 2

- lens: US5128805A/embodiment-2
- source: US5128805A
- example: Embodiment 2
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
| 1 | 36.22 | 3.55 | 30.8 | 1.142 | 22.951 | 9.296 | 47.6656 |
| 2 | 85.09 | not given | not given | 16.965 | 9.498 | 3.483 | 66.6039 |
| 3 | 130.28 | 4.8 | 9.4 | 24.175 | 2.875 | 2.151 | 71.7711 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2.7 | 1.51633/64.15 |  |
| 2 | infinity | 0.7 | air |  |
| 3 | 171.9251 | 2.31 | 1.80518/25.43 |  |
| 4 | 43.9858 | 7.05 | 1.54771/62.83 |  |
| 5 | -424.7248 | 0.1 | air |  |
| 6 | 47.2151 | 4.59 | 1.78590/44.18 |  |
| 7 | 434.2135 | d7 | air |  |
| 8 | 219.8891 | 1.28 | 1.69680/56.49 |  |
| 9 | 18.0418 | 4.4 | air |  |
| 10 | 465.7636 | 1.15 | 1.72916/54.68 |  |
| 11 | 20.4644 | 3.47 | 1.84666/23.78 |  |
| 12 | -1550.1803 | 1.92 | air |  |
| 13 | -25.4437 | 1.18 | gradient 1 |  |
| 14 | -351.6723 | d14 | air |  |
| 15 | 41.4993 | 4.34 | 1.58913/60.97 |  |
| 16 | -44.094 | 0.1 | air |  |
| 17 | 41.9562 | 3.34 | 1.53172/48.90 |  |
| 18 | -32443.9329 | 2.09 | air |  |
| 19 | -35.9427 | 1 | 1.80518/25.43 |  |
| 20 | 614.1617 | 1.4 | air |  |
| 21 | infinity | d21 | air | stop |
| 22 | 39.3991 | 8.48 | 1.58913/60.97 |  |
| 23 | -35.7298 | 5.07 | air |  |
| 24 | -26.2196 | 1 | 1.80440/39.58 |  |
| 25 | 39.5564 | 2.16 | air |  |
| 26 | -159.6063 | 3.2 | 1.57501/41.49 |  |
| 27 | -29.9656 | 0.1 | air |  |
| 28 | 57.4139 | 3.47 | 1.51821/65.04 |  |
| 29 | -83.5526 | d29 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.67 | -3.9699E-04 | -2.9892E-08 | -1.4954E-10 |
| 1 | 0.4861 | 1.68334 | -4.1864E-04 | -2.947E-08 | -1.5141E-10 |
| 1 | 0.6563 | 1.66428 | -3.8771E-04 | -3.0074E-08 | -1.4873E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.22 | mm | 0.145 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 85.09 | mm | 0.34 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 130.28 | mm | 0.521 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index of surface 24 is missing in the text of the table. The Abbe number 39.58 is printed, and
  in embodiment 1 it belongs to the index 1.80440, which makes the printed focal lengths right.
- The table was read by an AI from the text of the patent and traced before it was taken.
