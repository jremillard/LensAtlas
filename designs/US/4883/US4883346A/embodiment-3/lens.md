# Zoom lens for compact cameras with gradient glass, embodiment 3

- lens: US4883346A/embodiment-3
- source: US4883346A
- example: Embodiment 3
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

| position | focal length | F-number | d7 | d11 |
|---|---|---|---|---|
| 1 | 35 | 4.5 | 13.275 | 8.19739 |
| 2 | 70 | 5.6 | 1.231 | 46.733 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.4528 | 1.3111 | 1.75500/52.33 |  |
| 2 | 24.2133 | 2.0035 | air |  |
| 3 | -19.2261 | 1.1569 | gradient 1 |  |
| 4 | -38.3303 | 3.9678 | air |  |
| 5 | -6029.0384 | 2.7511 | gradient 2 |  |
| 6 | -22.7014 | 0.3 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -40.7058 | 2.3328 | gradient 3 |  |
| 9 | -17.7607 | 3.727 | air |  |
| 10 | -11.9236 | 0.9748 | 1.77250/49.66 |  |
| 11 | -55.4399 | d11 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.80518 | -3.4843E-04 | 9.1674E-07 |
| 1 | 0.4861 | 1.82776 | -3.5083E-04 | 1.0222E-06 |
| 1 | 0.6563 | 1.7961 | -3.474E-04 | 8.7154E-07 |
| 2 | 0.5876 | 1.6516 | -1.7722E-03 | -7.1744E-06 |
| 2 | 0.4861 | 1.65932 | -1.7708E-03 | -7.2119E-06 |
| 2 | 0.6563 | 1.64821 | -1.7728E-03 | -7.1583E-06 |
| 3 | 0.5876 | 1.7495 | 1.8825E-03 | 9.2239E-06 |
| 3 | 0.4861 | 1.76453 | 1.8983E-03 | 9.6639E-06 |
| 3 | 0.6563 | 1.74328 | 1.8757E-03 | 9.0353E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35 | mm | 0.14 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | table of the variable spaces |
| bf_1 | back focal length | position 1 | 8.2 | mm | 0.05 | printed | f_BW in the heading of embodiment 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the radius of surface 9 as -7.7607. With it the printed focal lengths do not
  follow. The digit 1 in front is lost; embodiment 8, which is nearly the same lens, has -17.6776.
  With -17.7607 they do, so this is taken for a misprint and corrected here.
- The table was read by an AI from the text of the patent and traced before it was taken.
