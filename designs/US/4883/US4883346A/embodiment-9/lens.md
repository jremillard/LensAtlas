# Zoom lens for compact cameras with gradient glass, embodiment 9

- lens: US4883346A/embodiment-9
- source: US4883346A
- example: Embodiment 9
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

| position | focal length | F-number | d7 | d9 | d11 |
|---|---|---|---|---|---|
| 1 | 35 | 4.5 | 13.143 | 4.37 | 8.2023 |
| 2 | 70 | 5.6 | 1.862 | 4.215 | 45.8097 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.4178 | 1.5026 | 1.74100/52.68 | asphere |
| 2 | 20.0852 | 2.0614 | air |  |
| 3 | -18.586 | 1.0135 | 1.85026/32.28 |  |
| 4 | -66.8744 | 3.2243 | air |  |
| 5 | 74.5313 | 3.0825 | gradient 1 |  |
| 6 | -21.1356 | 0.1703 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -36.1525 | 2.0249 | gradient 2 |  |
| 9 | -17.8334 | d9 | air |  |
| 10 | -12.0101 | 1.2 | 1.77250/49.66 |  |
| 11 | -52.528 | d11 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 1.1519E-05 | 1.2714E-07 | 2.9226E-09 |

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.62299 | -1.7789E-03 | -6.599E-06 |
| 1 | 0.4861 | 1.63045 | -1.7625E-03 | -6.5118E-06 |
| 1 | 0.6563 | 1.61974 | -1.7859E-03 | -6.6364E-06 |
| 2 | 0.5876 | 1.72342 | 1.9394E-03 | 9.4928E-06 |
| 2 | 0.4861 | 1.73689 | 1.9201E-03 | 9.8225E-06 |
| 2 | 0.6563 | 1.71783 | 1.9477E-03 | 9.3514E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35 | mm | 0.14 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | table of the variable spaces |
| bf_1 | back focal length | position 1 | 8.2 | mm | 0.05 | printed | f_BW in the heading of embodiment 9 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The thickness of surface 10 is missing in the text of the table (d_10 = is followed by the index).
  It is calculated from the printed focal lengths and the printed back focal length, which it makes
  right together.
- The table was read by an AI from the text of the patent and traced before it was taken.
