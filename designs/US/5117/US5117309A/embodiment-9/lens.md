# Zoom lens with gradient glass, large zoom range, embodiment 9

- lens: US5117309A/embodiment-9
- source: US5117309A
- example: Embodiment 9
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
- Stop: surface 11.
- Aperture: see the table.
- Field: not given in the text.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d10 | d15 | d19 |
|---|---|---|---|---|---|---|
| 1 | 36.2 | 4.65 | 2.303 | 0.201 | 9.527 | 6.99969 |
| 2 | 60.5 | not given | 3.881 | 2.421 | 4.987 | 21.129 |
| 3 | 101.12 | 6.73 | 8.783 | 2.94 | 1.392 | 41.0142 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.8237 | 1.0763 | 1.83481/42.72 |  |
| 2 | 13.8718 | 2.7803 | 1.69680/55.52 |  |
| 3 | 39.5808 | 0.12 | air |  |
| 4 | 14.933 | 2.6 | 1.61700/62.79 |  |
| 5 | 53.005 | d5 | air |  |
| 6 | -21.7602 | 0.7633 | 1.77250/49.66 |  |
| 7 | 49.2205 | 0.15 | air |  |
| 8 | 19.9897 | 1.8119 | 1.84666/23.78 |  |
| 9 | 19.4923 | 2.5538 | 1.61700/62.79 |  |
| 10 | -23.519 | d10 | air |  |
| 11 | infinity | 1.6286 | air | stop |
| 12 | -17.2394 | 1.4808 | 1.80610/40.95 |  |
| 13 | -63.3648 | 0.8359 | air |  |
| 14 | 27.3754 | 3.6414 | 1.60729/59.38 |  |
| 15 | -16.9288 | d15 | air | asphere |
| 16 | -14.839 | 1.1025 | gradient 1 |  |
| 17 | -40.8072 | 3.706 | air |  |
| 18 | -11.8238 | 1.1064 | 1.77250/49.66 |  |
| 19 | -28.6253 | d19 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 15 | 0 | 1.0683E-04 | 8.364E-08 | 3.0357E-09 |

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.69895 | -2.4603E-03 | -1.5455E-06 | -5.7306E-09 |
| 1 | 0.4861 | 1.71543 | -2.8865E-03 | 5.868E-06 | -5.8942E-08 |
| 1 | 0.6563 | 1.69223 | -2.2776E-03 | -4.7227E-06 | 1.7074E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 60.5 | mm | 0.242 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 101.12 | mm | 0.404 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
