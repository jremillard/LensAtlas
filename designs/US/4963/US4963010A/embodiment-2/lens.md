# Compact two-group zoom lens with gradient glass in the front group, embodiment 2

- lens: US4963010A/embodiment-2
- source: US4963010A
- example: Embodiment 2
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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d9 |
|---|---|---|---|---|---|
| 1 | 1 | 4.6 | 30.95 | 0.383 | 0.237715 |
| 2 | 1.372 | not given | not given | 0.215 | 0.653169 |
| 3 | 1.886 | 5.7 | 17.65 | 0.092 | 1.22609 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.7821 | 0.0763 | gradient 1 |  |
| 2 | 2.0722 | 0.0283 | air |  |
| 3 | infinity | 0.1819 | air | stop |
| 4 | -2.531 | 0.0908 | gradient 2 |  |
| 5 | -0.4123 | d5 | air |  |
| 6 | -0.6054 | 0.0935 | 1.57135/52.92 | asphere |
| 7 | -0.5065 | 0.1301 | air |  |
| 8 | -0.3529 | 0.0307 | 1.74100/52.68 |  |
| 9 | -1.1163 | d9 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.6117E+00 | 1.0259E+01 | 7.1643E+01 | -1.1396E+02 |

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.5927 | -8.779E-01 | 2.3776E+01 | 2.1675E+02 |
| 2 | 0.5876 | 1.62029 | -4.2139E-01 | -5.7137E-01 | -7.0888E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 1.372 | mm | 0.00549 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 1.886 | mm | 0.00754 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The C line of both gradient glasses is garbled in the print (N40 = -0.10505 x 10 beside 23.8 and
  22.9 for the d and F lines), so only the d line is listed.
- The patent gives all lengths for a focal length of 1 at the short end.
- The table was read by an AI from the text of the patent and traced before it was taken.
