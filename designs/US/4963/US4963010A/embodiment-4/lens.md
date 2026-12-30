# Compact two-group zoom lens with gradient glass in the front group, embodiment 4

- lens: US4963010A/embodiment-4
- source: US4963010A
- example: Embodiment 4
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: radial gradient index, model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a compact camera, with only two groups. The front group has only two lenses, both of
gradient glass, with the stop between them. From Olympus.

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
- Stop: surface 3.
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d9 |
|---|---|---|---|---|---|
| 1 | 1 | 4.6 | 30.95 | 0.382 | 0.23612 |
| 2 | 1.373 | not given | not given | 0.212 | 0.647188 |
| 3 | 1.886 | 5.7 | 17.65 | 0.087 | 1.21766 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.8847 | 0.0755 | gradient 1 |  |
| 2 | 1.3158 | 0.1278 | air |  |
| 3 | infinity | 0.0833 | air | stop |
| 4 | -2.5767 | 0.0921 | gradient 2 |  |
| 5 | -0.4284 | d5 | air |  |
| 6 | -0.6436 | 0.0925 | 1.57135/52.92 | asphere |
| 7 | -0.5028 | 0.1314 | air |  |
| 8 | -0.3474 | 0.0306 | 1.74100/52.68 |  |
| 9 | -1.1909 | d9 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.3666E+00 | 1.1237E+01 | 7.5026E+01 | -1.1664E+02 |

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.60358 | -8.9255E-01 | 2.3545E+01 | 2.2305E+02 |
| 1 | 0.4861 | 1.61488 | -8.7275E-01 | 2.3967E+01 | 2.2572E+02 |
| 1 | 0.6563 | 1.599 | -9.006E-01 | 2.3375E+01 | 2.2195E+02 |
| 2 | 0.5876 | 1.65195 | -3.3301E-01 | -5.3317E-01 | -1.1279E+01 |
| 2 | 0.4861 | 1.65969 | -3.2114E-01 | -1.5695E-01 | -7.8947E+00 |
| 2 | 0.6563 | 1.64855 | -3.3824E-01 | -6.9866E-01 | -1.2768E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 1.373 | mm | 0.00549 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 1.886 | mm | 0.00754 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives all lengths for a focal length of 1 at the short end.
- The table was read by an AI from the text of the patent and traced before it was taken.
