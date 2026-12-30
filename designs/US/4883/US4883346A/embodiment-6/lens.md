# Zoom lens for compact cameras with gradient glass, embodiment 6

- lens: US4883346A/embodiment-6
- source: US4883346A
- example: Embodiment 6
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
| 1 | 35 | 4.5 | 12.937 | 8.20071 |
| 2 | 70 | 5.6 | 1.231 | 46.2507 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.6445 | 1.3491 | 1.75500/52.33 |  |
| 2 | 21.9641 | 2.1998 | air |  |
| 3 | -19.5442 | 1.1998 | gradient 1 |  |
| 4 | -39.2952 | 4.1421 | air |  |
| 5 | 205.1252 | 2.5463 | gradient 2 |  |
| 6 | -24.4598 | 0.3 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -43.4207 | 2.4184 | gradient 3 |  |
| 9 | -17.5018 | 3.5072 | air |  |
| 10 | -11.7586 | 1.1998 | 1.77250/49.66 |  |
| 11 | -61.0867 | d11 | air | asphere |

Materials are index / Abbe number, or a gradient glass of the table below.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | -4.1896E-06 | 7.3167E-08 | -2.8921E-10 |

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.80518 | -2.8294E-04 | -4.0304E-08 |
| 1 | 0.4861 | 1.82776 | -2.8298E-04 | 9.0021E-08 |
| 1 | 0.6563 | 1.7961 | -2.8292E-04 | -9.6158E-08 |
| 2 | 0.5876 | 1.6516 | -1.8246E-03 | -8.0643E-06 |
| 2 | 0.4861 | 1.65932 | -1.8201E-03 | -8.0392E-06 |
| 2 | 0.6563 | 1.64821 | -1.8264E-03 | -8.0751E-06 |
| 3 | 0.5876 | 1.7495 | 1.9075E-03 | 9.2067E-06 |
| 3 | 0.4861 | 1.76453 | 1.9231E-03 | 9.6632E-06 |
| 3 | 0.6563 | 1.74328 | 1.901E-03 | 9.0111E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35 | mm | 0.14 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | table of the variable spaces |
| bf_1 | back focal length | position 1 | 8.2 | mm | 0.05 | printed | f_BW in the heading of embodiment 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
