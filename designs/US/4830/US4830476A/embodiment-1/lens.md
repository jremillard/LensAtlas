# Compact two-group zoom lens with gradient glass, embodiment 1

- lens: US4830476A/embodiment-1
- source: US4830476A
- example: Embodiment 1
- type: zoom lens
- elements: 4
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 2
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a compact 35 mm camera. The front group is positive, the rear group negative, and
only four lenses are used. Three of them are made of gradient glass whose index changes with the
distance from the axis. From Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at infinity.
- Stop: surface 5.
- Aperture: see the table.
- Field: not given in the text.
- Wavelengths: 0.4358, 0.5876 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d9 |
|---|---|---|---|---|
| 1 | 36.3 | 4.5 | 13.655 | 8.32857 |
| 2 | 68.5 | 5.6 | 4.113 | 41.2259 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.7617 | 1.1211 | gradient 1 |  |
| 2 | 31.8042 | 10.7569 | air |  |
| 3 | 56.277 | 5.4129 | gradient 2 |  |
| 4 | -20.4627 | 1.0133 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | -31.5075 | 2.8218 | gradient 3 |  |
| 7 | -19.5082 | 6.2189 | air |  |
| 8 | -12.6458 | 2.6238 | 1.77250 |  |
| 9 | -65.8999 | d9 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.71736 | 9.155E-04 | 2.4292E-05 |
| 1 | 0.4358 | 1.74915 | 9.3262E-04 | 2.4529E-05 |
| 2 | 0.5876 | 1.603 | -3.1789E-04 | -1.4328E-06 |
| 2 | 0.4358 | 1.61437 | -2.9503E-04 | -9.9455E-07 |
| 3 | 0.5876 | 1.85026 | 1.3102E-03 | 2.4247E-06 |
| 3 | 0.4358 | 1.8845 | 1.3616E-03 | 3.0063E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.3 | mm | 0.145 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 68.5 | mm | 0.274 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
