# Zoom lens for compact cameras with gradient glass, embodiment 14

- lens: US4883346A/embodiment-14
- source: US4883346A
- example: Embodiment 14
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
| 1 | 36 | 3.6 | 14.852 | 6.99912 |
| 2 | 68 | 6.7 | 2.002 | 44.5637 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.3624 | 1.3112 | 1.75500/52.33 |  |
| 2 | 21.1649 | 1.903 | air |  |
| 3 | -22.0422 | 1.1019 | 1.80518/25.43 |  |
| 4 | -102.602 | 2.4438 | air |  |
| 5 | -2120.0017 | 2.6003 | gradient 1 |  |
| 6 | -18.5745 | 0.4133 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -25.831 | 2.3014 | 1.76200/40.10 | asphere |
| 9 | -17.7432 | 3.9299 | air |  |
| 10 | -11.4469 | 2.1432 | 1.77250/49.66 |  |
| 11 | -37.0819 | d11 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | 2.9302E-05 | 1.8157E-07 | 1.2399E-09 |

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.62299 | -1.5322E-03 | -2.6903E-06 |
| 1 | 0.4861 | 1.63045 | -1.5574E-03 | -2.8616E-06 |
| 1 | 0.6563 | 1.61974 | -1.5214E-03 | -2.6169E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 68 | mm | 0.272 | printed | table of the variable spaces |
| bf_1 | back focal length | position 1 | 7 | mm | 0.05 | printed | f_BW in the heading of embodiment 14 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
