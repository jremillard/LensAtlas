# Zoom lens with gradient glass, large zoom range, embodiment 3

- lens: US5117309A/embodiment-3
- source: US5117309A
- example: Embodiment 3
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens with a large zoom range for compact and video cameras. One or two lenses are made of
gradient glass. The index and the dispersion change together with the distance from the axis, so a
single lens can be free of color and no pair of lenses with opposite power is needed. From Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at infinity.
- Stop: surface 13.
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 9.27 | 2.9 | 25.24 | 1 | 16.273 | 4.108 |
| 2 | 22.2 | 2.9 | not given | 12.531 | 1 | 7.85 |
| 3 | 52.36 | 2.9 | 4.41 | 19.568 | 0.803 | 1.011 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.6451 | 1 | 1.84666/23.78 |  |
| 2 | 27.0233 | 0.233 | air |  |
| 3 | 26.7193 | 4.2 | 1.77250/49.66 |  |
| 4 | -191.0685 | 0.15 | air |  |
| 5 | 28.4222 | 2.8 | 1.74100/52.68 |  |
| 6 | 59.6488 | d6 | air |  |
| 7 | -417.3327 | 1.0358 | 1.77250/49.66 |  |
| 8 | 10.3383 | 2.1 | air |  |
| 9 | -15.6341 | 1.365 | gradient 1 |  |
| 10 | -28.6667 | d10 | air |  |
| 11 | -56.7484 | 1.0165 | 1.72916/54.68 |  |
| 12 | 84.5469 | d12 | air |  |
| 13 | infinity | 0.3091 | air | stop |
| 14 | 14.3583 | 1.85 | 1.77250/49.66 |  |
| 15 | -56.9419 | 0.8779 | air |  |
| 16 | 18.3068 | 1.8 | 1.77250/49.66 |  |
| 17 | -19.2416 | 0.5 | air |  |
| 18 | -13.3962 | 1.2104 | 1.84666/23.78 |  |
| 19 | 53.8736 | 6.1299 | air |  |
| 20 | 11.4516 | 0.8201 | 1.80440/39.58 |  |
| 21 | 6.8731 | 4.8077 | air |  |
| 22 | 14.2505 | 2 | 1.77250/49.66 |  |
| 23 | -79.6158 | 5 | air |  |
| 24 | infinity | 5.1 | 1.54771/62.83 |  |
| 25 | infinity | 1.21 | air |  |
| 26 | infinity | 0.6 | 1.48749/70.20 |  |
| 27 | infinity | 0.01048564 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.6968 | -2.4792E-04 | -1.4107E-05 |
| 1 | 0.4861 | 1.70552 | -6.8178E-04 | -1.4354E-05 |
| 1 | 0.6563 | 1.69297 | -6.198E-05 | -1.4001E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.27 | mm | 0.0371 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 22.2 | mm | 0.0888 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 52.36 | mm | 0.209 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
