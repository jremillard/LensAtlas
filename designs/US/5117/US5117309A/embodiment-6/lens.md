# Zoom lens with gradient glass, large zoom range, embodiment 6

- lens: US5117309A/embodiment-6
- source: US5117309A
- example: Embodiment 6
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
- Stop: surface 10.
- Aperture: see the table.
- Field: not given in the text.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d14 | d20 |
|---|---|---|---|---|---|
| 1 | 36.2 | 4.65 | 2.806 | 7.298 | 6.99878 |
| 2 | 60.5 | not given | 11.756 | 3.718 | 20.8185 |
| 3 | 101.15 | 6.73 | 15.823 | 1.2 | 45.0798 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.2967 | 1.1011 | 1.83481/42.72 |  |
| 2 | 17.2869 | 3.2 | 1.69680/56.49 |  |
| 3 | 56.6539 | 0.6725 | air |  |
| 4 | 17.6783 | 3.023 | 1.61700/62.79 |  |
| 5 | 41.2464 | d5 | air |  |
| 6 | -18.0245 | 1.1242 | 1.77250/49.66 |  |
| 7 | -64.6503 | 0.1629 | air |  |
| 8 | 24.8362 | 1.3483 | 1.84666/23.78 |  |
| 9 | 32.7567 | 0.9273 | air |  |
| 10 | infinity | 1.5166 | air | stop |
| 11 | 22.2897 | 2.385 | 1.56016/60.30 |  |
| 12 | -29.7301 | 0.7199 | air | asphere |
| 13 | -19.971 | 4.1185 | gradient 1 |  |
| 14 | -14.5467 | d14 | air |  |
| 15 | -49.6669 | 2.9985 | gradient 2 |  |
| 16 | -60.3853 | 4.4609 | air |  |
| 17 | -11.8362 | 1.6798 | 1.77250/49.66 |  |
| 18 | -30.1955 | 1.0251 | air |  |
| 19 | -81.7818 | 2.4334 | 1.74100/52.68 |  |
| 20 | -686.9222 | d20 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | 3.1483E-07 | -1.0516E-07 | 2.52E-09 |

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.7725 | -4.1885E-04 | 1.968E-05 | 7.1278E-08 |
| 1 | 0.4861 | 1.78337 | -3.6069E-04 | 1.9749E-05 | 7.6381E-08 |
| 1 | 0.6563 | 1.7678 | -4.4378E-04 | 1.965E-05 | 6.9091E-08 |
| 2 | 0.5876 | 1.78472 | 1.7114E-03 | -1.8026E-05 | 1.1881E-08 |
| 2 | 0.4861 | 1.80648 | 1.6409E-03 | -1.7208E-05 | 3.2878E-09 |
| 2 | 0.6563 | 1.77596 | 1.7416E-03 | -1.8377E-05 | 1.5564E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 60.5 | mm | 0.242 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 101.15 | mm | 0.405 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A4 of the asphere is printed as 0.31483, x 10^-6, with a stray comma. It is read as 0.31483 x
  10^-6.
- The table was read by an AI from the text of the patent and traced before it was taken.
