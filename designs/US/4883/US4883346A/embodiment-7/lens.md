# Zoom lens for compact cameras with gradient glass, embodiment 7

- lens: US4883346A/embodiment-7
- source: US4883346A
- example: Embodiment 7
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
| 1 | 35 | 4.5 | 12.916 | 8.20115 |
| 2 | 70 | 5.6 | 1.72 | 45.1589 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.5726 | 1.8958 | 1.74320/49.31 | asphere |
| 2 | 19.794 | 2.003 | air |  |
| 3 | -18.3821 | 1.0006 | gradient 1 |  |
| 4 | -89.8892 | 3.0754 | air |  |
| 5 | 74.5095 | 1.7069 | gradient 2 |  |
| 6 | -16.9834 | 0.3849 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -41.0496 | 1.9435 | gradient 3 |  |
| 9 | -17.1958 | 3.5933 | air |  |
| 10 | -11.0416 | 1.28 | 1.77250/49.66 |  |
| 11 | -50.1112 | d11 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 2.0143E-05 | 1.7956E-07 | 7.9702E-09 |

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.80518 | 1.2217E-03 | 0 |
| 1 | 0.4861 | 1.82775 | 1.2352E-03 | -9.1424E-07 |
| 1 | 0.6563 | 1.79609 | 1.2159E-03 | -1.3228E-06 |
| 2 | 0.5876 | 1.61765 | -1.4296E-03 | -9.4554E-06 |
| 2 | 0.4861 | 1.62547 | -1.4208E-03 | -9.3575E-06 |
| 2 | 0.6563 | 1.61425 | -1.4334E-03 | -9.4973E-06 |
| 3 | 0.5876 | 1.7495 | 2.3389E-03 | 1.3302E-05 |
| 3 | 0.4861 | 1.76453 | 2.3482E-03 | 1.3854E-05 |
| 3 | 0.6563 | 1.74328 | 2.3349E-03 | 1.3065E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35 | mm | 0.14 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | table of the variable spaces |
| bf_1 | back focal length | position 1 | 8.2 | mm | 0.05 | printed | f_BW in the heading of embodiment 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
