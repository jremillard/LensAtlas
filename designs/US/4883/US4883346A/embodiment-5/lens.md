# Zoom lens for compact cameras with gradient glass, embodiment 5

- lens: US4883346A/embodiment-5
- source: US4883346A
- example: Embodiment 5
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: radial gradient index, model glass
- configurations: 2
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens with two groups for a compact 35 mm camera. The rear group has negative power and stands
close to the film, which keeps the camera flat. Lenses of gradient glass whose index changes with
the distance from the axis share the work of the rear group and take away its distortion. The back
focal length at the short end is printed as well. From Olympus.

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
- Stop: surface 7.
- Aperture: see the table.
- Field: not given in the text.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d7 | d11 |
|---|---|---|---|---|
| 1 | 35 | 4.5 | 12.79 | 8.20055 |
| 2 | 70 | 5.6 | 1.231 | 46.1456 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.4363 | 1.4857 | 1.75500/52.33 |  |
| 2 | 24.2529 | 2.098 | air | asphere |
| 3 | -19.2206 | 1.1989 | gradient 1 |  |
| 4 | -38.4687 | 3.9932 | air |  |
| 5 | 2333.457 | 2.7308 | gradient 2 |  |
| 6 | -22.6839 | 0.3 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -41.0194 | 2.2742 | gradient 3 |  |
| 9 | -17.7579 | 3.6343 | air |  |
| 10 | -11.9182 | 1.2946 | 1.77250/49.66 |  |
| 11 | -60.4701 | d11 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -9.7173E-07 | -2.2867E-08 | 1.0768E-09 |

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.80518 | -2.6867E-04 | -1.6492E-07 |
| 1 | 0.4861 | 1.82776 | -2.6859E-04 | -6.05E-08 |
| 1 | 0.6563 | 1.7961 | -2.6872E-04 | -2.2115E-07 |
| 2 | 0.5876 | 1.6516 | -1.8323E-03 | -7.172E-06 |
| 2 | 0.4861 | 1.65932 | -1.8283E-03 | -7.178E-06 |
| 2 | 0.6563 | 1.64821 | -1.8336E-03 | -7.1688E-06 |
| 3 | 0.5876 | 1.7495 | 1.9263E-03 | 9.2887E-06 |
| 3 | 0.4861 | 1.76453 | 1.941E-03 | 9.6569E-06 |
| 3 | 0.6563 | 1.74328 | 1.9214E-03 | 9.166E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35 | mm | 0.14 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | table of the variable spaces |
| bf_1 | back focal length | position 1 | 8.2 | mm | 0.05 | printed | f_BW in the heading of embodiment 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
