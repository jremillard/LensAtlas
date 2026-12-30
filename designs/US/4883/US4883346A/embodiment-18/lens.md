# Zoom lens for compact cameras with gradient glass, embodiment 18

- lens: US4883346A/embodiment-18
- source: US4883346A
- example: Embodiment 18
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
| 1 | 36 | 4.6 | 13.819 | 7.66747 |
| 2 | 68 | 5.7 | 2.568 | 44.1605 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.9204 | 2.5093 | gradient 1 |  |
| 2 | 43.6307 | 4.6361 | air |  |
| 3 | infinity | 3.2576 | air | stop |
| 4 | -57.0376 | 3.0215 | gradient 2 |  |
| 5 | -14.2817 | d5 | air |  |
| 6 | -23.4348 | 3.3659 | 1.58913/60.97 | asphere |
| 7 | -19.1641 | 4.1762 | air |  |
| 8 | -12.7424 | 1.47 | 1.74320/49.31 |  |
| 9 | -38.5289 | d9 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 3.2382E-05 | 2.3966E-07 | 8.1673E-10 | -1.1821E-12 |

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.60311 | -5.2215E-04 | 1.2795E-05 | 8.2122E-08 |
| 1 | 0.4861 | 1.61017 | -4.8933E-04 | 1.3026E-05 | 8.3205E-08 |
| 1 | 0.6563 | 1.60024 | -5.3549E-04 | 1.2701E-05 | 8.1682E-08 |
| 2 | 0.5876 | 1.60311 | -3.1362E-04 | -5.1626E-07 | 6.3636E-08 |
| 2 | 0.4861 | 1.61002 | -3.2571E-04 | -3.8892E-07 | 6.4434E-08 |
| 2 | 0.6563 | 1.60008 | -3.0832E-04 | -5.721E-07 | 6.3286E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 68 | mm | 0.272 | printed | table of the variable spaces |
| bf_1 | back focal length | position 1 | 7.7 | mm | 0.05 | printed | f_BW in the heading of embodiment 18 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints N2 of the second gradient at the d line as +0.51626 x 10^-6. The values at the C
  and F lines, -0.57210 x 10^-6 and -0.38892 x 10^-6, show that the minus sign is lost, and it is
  added here.
- The table was read by an AI from the text of the patent and traced before it was taken.
