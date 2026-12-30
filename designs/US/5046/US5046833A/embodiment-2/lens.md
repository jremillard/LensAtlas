# Zoom lens with gradient glass, first group negative, embodiment 2

- lens: US5046833A/embodiment-2
- source: US5046833A
- example: Embodiment 2
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a 35 mm camera (embodiment 5: for a small format) whose front group is negative. One
or two lenses are made of gradient glass whose index changes with the distance from the axis, so the
lens has few elements. From Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at infinity.
- Stop: surface 9.
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d16 |
|---|---|---|---|---|---|
| 1 | 36.22 | 3.42 | 31.85 | 22.817 | 2.8 |
| 2 | 50 | not given | not given | 9.856 | 11.918 |
| 3 | 67.5 | 4.8 | 17.5 | 1 | 23.535 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.8754 | 1.6 | 1.69680/55.52 |  |
| 2 | 17.5754 | 7.6 | air |  |
| 3 | -52.462 | 1.4 | 1.69680/55.52 |  |
| 4 | -99.1996 | 0.2 | air |  |
| 5 | 23.3579 | 2.6 | 1.78472/25.68 |  |
| 6 | 29.7418 | d6 | air |  |
| 7 | 26.5914 | 3.6 | 1.65160/58.67 |  |
| 8 | -84.9482 | 1.2 | air |  |
| 9 | infinity | 0.8 | air | stop |
| 10 | 22.6771 | 3.8 | 1.69350/53.23 |  |
| 11 | -42.7009 | 1 | 1.74077/27.79 |  |
| 12 | 100.1443 | 0.95 | air |  |
| 13 | -53.8168 | 3.3958 | 1.83400/37.16 |  |
| 14 | 19.0106 | 2.0913 | air |  |
| 15 | -286.4909 | 2.8 | 1.72342/38.03 |  |
| 16 | -26.0144 | d16 | air |  |
| 17 | -20 | 2.2328 | gradient 1 |  |
| 18 | -21 | 38.62391 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.52257 | -3.3607E-04 | -2.3307E-07 |
| 1 | 0.4861 | 1.52861 | -3.4138E-04 | -2.3307E-07 |
| 1 | 0.6563 | 1.51991 | -3.338E-04 | -2.3307E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.22 | mm | 0.145 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 67.5 | mm | 0.27 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
