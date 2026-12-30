# Zoom lens for compact cameras with gradient glass, embodiment 19

- lens: US4883346A/embodiment-19
- source: US4883346A
- example: Embodiment 19
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: radial gradient index, model glass
- configurations: 2
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens with two groups for a compact 35 mm camera. The rear group has negative power and stands
close to the film, which keeps the camera flat. The front group has only two lenses, both of
gradient glass, one on each side of the stop. The back focal length at the short end is printed as
well. From Olympus.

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
- Field: not given in the text.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d9 |
|---|---|---|---|---|
| 1 | 36 | 4.6 | 13.797 | 7.87529 |
| 2 | 68 | 5.7 | 2.891 | 43.9682 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.1708 | 2.5829 | gradient 1 |  |
| 2 | 47.6212 | 4.7629 | air |  |
| 3 | infinity | 3.4884 | air | stop |
| 4 | -79.3179 | 3.1657 | gradient 2 |  |
| 5 | -14.9038 | d5 | air |  |
| 6 | -22.2529 | 3.3343 | 1.58913/60.97 | asphere |
| 7 | -18.4563 | 4.3562 | air |  |
| 8 | -12.6713 | 1.47 | 1.74320/49.31 |  |
| 9 | -39.0611 | d9 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 3.2382E-05 | 2.3966E-07 | 8.1673E-10 | -1.1821E-12 |

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.60311 | -6.0275E-04 | 1.224E-05 | 8.0291E-08 |
| 1 | 0.4861 | 1.61017 | -5.6486E-04 | 1.2461E-05 | 8.1349E-08 |
| 1 | 0.6563 | 1.60024 | -6.1815E-04 | 1.215E-05 | 7.986E-08 |
| 2 | 0.5876 | 1.60311 | -3.9733E-04 | -1.1177E-06 | 2.7819E-08 |
| 2 | 0.4861 | 1.61002 | -4.1265E-04 | -8.4199E-07 | 2.8168E-08 |
| 2 | 0.6563 | 1.60008 | -3.9061E-04 | -1.2386E-06 | 2.7666E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 68 | mm | 0.272 | printed | table of the variable spaces |
| bf_1 | back focal length | position 1 | 7.9 | mm | 0.05 | printed | f_BW in the heading of embodiment 19 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
