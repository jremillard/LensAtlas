# Zoom lens with gradient glass, large zoom range, embodiment 10

- lens: US5117309A/embodiment-10
- source: US5117309A
- example: Embodiment 10
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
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
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at infinity.
- Stop: surface 12.
- Aperture: see the table.
- Field: not given in the text.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d16 | d20 |
|---|---|---|---|---|---|
| 1 | 36.2 | 4.65 | 2.371 | 8.608 | 6.99872 |
| 2 | 60.5 | not given | 8.215 | 4.106 | 20.4041 |
| 3 | 101.15 | 6.73 | 11.349 | 1.001 | 43.2751 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.8983 | 1.0763 | 1.83481/42.72 |  |
| 2 | 15.3667 | 3.0209 | 1.69680/56.49 |  |
| 3 | 44.2457 | 0.12 | air |  |
| 4 | 12.9571 | 2.6237 | 1.61700/62.79 | asphere |
| 5 | 49.7031 | d5 | air |  |
| 6 | -19.224 | 0.801 | 1.77250/49.66 |  |
| 7 | 97.2859 | 0.2045 | air |  |
| 8 | 25.018 | 1.2 | 1.84666/23.78 |  |
| 9 | 21.9566 | 0.12 | air |  |
| 10 | 14.5899 | 1.8 | 1.56384/60.69 |  |
| 11 | -47.5697 | 0.4372 | air |  |
| 12 | infinity | 1.2928 | air | stop |
| 13 | -63.4292 | 1.2 | 1.80610/40.95 |  |
| 14 | -46.5385 | 0.7321 | air |  |
| 15 | 141.8156 | 2.8604 | gradient 1 |  |
| 16 | -23.9114 | d16 | air |  |
| 17 | -13.6068 | 1.2521 | gradient 2 |  |
| 18 | -50.9149 | 4.0284 | air |  |
| 19 | -11.5646 | 1.2522 | 1.77250/49.66 |  |
| 20 | -20.6898 | d20 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | -1.1836E-05 | -1.3779E-08 | -6.8096E-10 |

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.60311 | 2.745E-05 | 2.6422E-05 | 6.1383E-07 |
| 1 | 0.4861 | 1.61002 | 2.7224E-05 | 2.7593E-05 | 6.4121E-07 |
| 1 | 0.6563 | 1.60008 | 2.7547E-05 | 2.592E-05 | 6.021E-07 |
| 2 | 0.5876 | 1.6968 | -1.5538E-03 | -1.0118E-05 | 3.1305E-08 |
| 2 | 0.4861 | 1.70552 | -1.7262E-03 | -8.5303E-06 | 2.6578E-08 |
| 2 | 0.6563 | 1.69297 | -1.4799E-03 | -1.0798E-05 | 3.3331E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 60.5 | mm | 0.242 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 101.15 | mm | 0.405 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index of surface 8 is missing in the text of the table. The Abbe number 23.78 is printed, and
  in all other embodiments it belongs to the index 1.84666, which makes the printed focal lengths
  right.
- The table was read by an AI from the text of the patent and traced before it was taken.
