# Zoom lens with gradient glass in several groups, embodiment 3

- lens: US5184251A/embodiment-3
- source: US5184251A
- example: Embodiment 3
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: radial gradient index, model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a 35 mm camera in which most lenses are thick lenses of gradient glass; each group
can then be a single lens. From Olympus.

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
- Half field: see the table.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d13 |
|---|---|---|---|---|---|---|
| 1 | 50 | 4 | 23.75 | 28.608 | 34.093 | 6.1809 |
| 2 | 70 | not given | not given | 18.105 | 8.536 | 47.8531 |
| 3 | 100 | 6.4 | 12.1 | 1.6 | 3 | 73.0446 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.5893 | 2 | 1.81600/46.62 |  |
| 2 | 20.6799 | 4.7631 | air |  |
| 3 | 24.7601 | 5.4 | 1.67270/32.10 |  |
| 4 | 44.6225 | d4 | air | asphere |
| 5 | 35.3904 | 6.1705 | gradient 1 |  |
| 6 | 46.0826 | 4.2267 | air |  |
| 7 | infinity | 6.7524 | air | stop |
| 8 | -59.2165 | 6.8626 | gradient 2 |  |
| 9 | -128.3357 | d9 | air |  |
| 10 | -34.2443 | 5.4 | 1.67270/32.10 | asphere |
| 11 | -26.3212 | 3.8164 | air |  |
| 12 | -36.4872 | 2 | 1.81600/46.62 |  |
| 13 | -88.6752 | d13 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| surface | K | A4 | A6 |
|---|---|---|---|
| 4 | -0.5012 | -1.4095E-06 | -4.5252E-09 |
| 10 | 0.2286 | -1.2657E-06 | 9.0267E-10 |

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.72 | -1.4011E-03 | -1.8931E-06 | -2.8293E-09 |
| 1 | 0.4861 | 1.73001 | -1.4012E-03 | -1.8931E-06 | -2.8293E-09 |
| 1 | 0.6563 | 1.71568 | -1.4011E-03 | -1.8931E-06 | -2.8293E-09 |
| 2 | 0.5876 | 1.72 | -5.8409E-04 | 2.3383E-06 | 4.6865E-09 |
| 2 | 0.4861 | 1.73001 | -5.8409E-04 | 2.3383E-06 | 4.6865E-09 |
| 2 | 0.6563 | 1.71568 | -5.8409E-04 | 2.3383E-06 | 4.6865E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 50 | mm | 0.2 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 100 | mm | 0.4 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
