# Zoom lens with gradient glass, large zoom range, embodiment 5

- lens: US5117309A/embodiment-5
- source: US5117309A
- example: Embodiment 5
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
| 1 | 9.27 | 2.9 | 25.47 | 0.888 | 5.321 | 14.542 |
| 2 | 22.2 | 2.9 | not given | 12.672 | 5.841 | 2.238 |
| 3 | 52.36 | 2.9 | 4.38 | 19.33 | 0.41 | 1.011 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.797 | 1 | 1.84666/23.78 |  |
| 2 | 26.9133 | 0.233 | air |  |
| 3 | 26.2837 | 4.2 | 1.77250/49.66 |  |
| 4 | -382.4272 | 0.15 | air |  |
| 5 | 24.3713 | 2.8 | 1.74100/52.68 |  |
| 6 | 45.7028 | d6 | air |  |
| 7 | 29.9559 | 1.0358 | 1.77250/49.66 |  |
| 8 | 9.5948 | 2.1 | air |  |
| 9 | -12.8032 | 1 | gradient 1 |  |
| 10 | 28.7656 | d10 | air |  |
| 11 | 35.343 | 2 | 1.84666/23.78 |  |
| 12 | -119.6034 | d12 | air |  |
| 13 | infinity | 0.3091 | air | stop |
| 14 | 17.2712 | 1.85 | 1.77250/49.66 |  |
| 15 | -53.0379 | 0.2678 | air |  |
| 16 | 26.8789 | 1.8 | 1.77250/49.66 |  |
| 17 | -19.4678 | 0.5 | air |  |
| 18 | -14.066 | 1.2104 | 1.84666/23.78 |  |
| 19 | 61.3878 | 5.8557 | air |  |
| 20 | 16.596 | 0.8201 | 1.80440/39.58 |  |
| 21 | 8.3983 | 1.1971 | air |  |
| 22 | 17.0922 | 2 | 1.77250/49.66 |  |
| 23 | -32.3286 | 5 | air |  |
| 24 | infinity | 5.1 | 1.54771/62.83 |  |
| 25 | infinity | 1.21 | air |  |
| 26 | infinity | 0.6 | 1.48749/70.20 |  |
| 27 | infinity | 0.009972216 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.6968 | -1.9193E-05 | -8.3623E-06 |
| 1 | 0.4861 | 1.70552 | -5.2781E-05 | -8.5086E-06 |
| 1 | 0.6563 | 1.69297 | -4.7982E-06 | -8.2996E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.27 | mm | 0.0371 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 22.2 | mm | 0.0888 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 52.36 | mm | 0.209 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the radius of surface 2 as 29.9133. With it the printed focal lengths do not
  follow. With 26.9133 they do, so this is taken for a misprint and corrected here.
- The table was read by an AI from the text of the patent and traced before it was taken.
