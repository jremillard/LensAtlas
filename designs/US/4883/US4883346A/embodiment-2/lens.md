# Zoom lens for compact cameras with gradient glass, embodiment 2

- lens: US4883346A/embodiment-2
- source: US4883346A
- example: Embodiment 2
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
| 1 | 35 | 4.5 | 12.928 | 8.1992 |
| 2 | 70 | 5.6 | 2.139 | 43.9708 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.7085 | 1.8418 | 1.75500/52.33 |  |
| 2 | 20.9042 | 2.4544 | air |  |
| 3 | -18.0269 | 1.1188 | 1.78472/25.71 |  |
| 4 | -46.7211 | 3.3592 | air |  |
| 5 | 58.7399 | 2.8633 | gradient 1 |  |
| 6 | -18.8152 | 0.9381 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -30.6217 | 1.9907 | gradient 2 |  |
| 9 | -14.7794 | 3.1333 | air |  |
| 10 | -11.3408 | 1.1728 | gradient 3 |  |
| 11 | -66.9088 | d11 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.57135 | -1.1465E-03 | -4.6522E-06 |
| 1 | 0.4861 | 1.5789 | -1.1278E-03 | -4.4934E-06 |
| 1 | 0.6563 | 1.56811 | -1.1568E-03 | -4.7378E-06 |
| 2 | 0.5876 | 1.6516 | 7.0966E-04 | 7.9911E-06 |
| 2 | 0.4861 | 1.65932 | 6.075E-04 | 8.5338E-06 |
| 2 | 0.6563 | 1.64821 | 7.5055E-04 | 7.8103E-06 |
| 3 | 0.5876 | 1.834 | -5.0637E-04 | 2.7698E-07 |
| 3 | 0.4861 | 1.84982 | -5.4971E-04 | 2.4638E-07 |
| 3 | 0.6563 | 1.82738 | -4.9031E-04 | 2.9345E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35 | mm | 0.14 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | table of the variable spaces |
| bf_1 | back focal length | position 1 | 8.2 | mm | 0.05 | printed | f_BW in the heading of embodiment 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the radius of surface 3 as 18.0269. With it the printed focal lengths do not
  follow. With -18.0269 they do, so this is taken for a misprint and corrected here.
- The table was read by an AI from the text of the patent and traced before it was taken.
