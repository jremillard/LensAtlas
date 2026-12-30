# Zoom lens for compact cameras with gradient glass, embodiment 8

- lens: US4883346A/embodiment-8
- source: US4883346A
- example: Embodiment 8
- type: zoom lens
- elements: 5
- surfaces: sphere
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
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at infinity.
- Stop: surface 7.
- Aperture: see the table.
- Field: not given in the text.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d7 | d9 | d11 |
|---|---|---|---|---|---|
| 1 | 35 | 4.5 | 12.512 | 4.411 | 8.2017 |
| 2 | 70 | 5.6 | 1.998 | 3.736 | 44.8637 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.4527 | 1.3137 | 1.75500/52.33 |  |
| 2 | 24.3372 | 1.9792 | air |  |
| 3 | -19.2084 | 1.1935 | gradient 1 |  |
| 4 | -38.2095 | 4.1577 | air |  |
| 5 | 5926.5422 | 2.5335 | gradient 2 |  |
| 6 | -22.8478 | 0.2614 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -41.8496 | 2.2374 | gradient 3 |  |
| 9 | -17.6776 | d9 | air |  |
| 10 | -11.753 | 1.1997 | 1.77250/49.66 |  |
| 11 | -60.2779 | d11 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.80518 | -2.3934E-04 | -9.1348E-07 |
| 1 | 0.4861 | 1.82776 | -2.4013E-04 | -8.8446E-07 |
| 1 | 0.6563 | 1.7961 | -2.39E-04 | -9.2592E-07 |
| 2 | 0.5876 | 1.6516 | -1.8737E-03 | -7.6291E-06 |
| 2 | 0.4861 | 1.65932 | -1.8691E-03 | -7.5677E-06 |
| 2 | 0.6563 | 1.64821 | -1.8757E-03 | -7.6554E-06 |
| 3 | 0.5876 | 1.7495 | 1.9556E-03 | 8.8828E-06 |
| 3 | 0.4861 | 1.76453 | 1.9693E-03 | 9.447E-06 |
| 3 | 0.6563 | 1.74328 | 1.9497E-03 | 8.641E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35 | mm | 0.14 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | table of the variable spaces |
| bf_1 | back focal length | position 1 | 8.2 | mm | 0.05 | printed | f_BW in the heading of embodiment 8 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
