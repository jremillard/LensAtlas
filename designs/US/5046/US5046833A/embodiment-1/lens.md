# Zoom lens with gradient glass, first group negative, embodiment 1

- lens: US5046833A/embodiment-1
- source: US5046833A
- example: Embodiment 1
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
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

| position | focal length | F-number | half field (deg) | d4 | d9 |
|---|---|---|---|---|---|
| 1 | 36.22 | 3.54 | 32.1 | 31.741 | 45.6292 |
| 2 | 50 | not given | not given | 13.597 | 54.6319 |
| 3 | 67.55 | 4.8 | 17.7 | 1.2 | 66.1022 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.8623 | 2.2 | 1.69680/55.52 |  |
| 2 | 19.0466 | 8.6994 | air |  |
| 3 | 29.0644 | 4.6 | 1.78472/25.68 |  |
| 4 | 38.3187 | d4 | air | asphere |
| 5 | 35.2196 | 3.6182 | gradient 1 |  |
| 6 | 35.4007 | 4.888 | air |  |
| 7 | infinity | 6.9481 | air | stop |
| 8 | -48.8978 | 6.4536 | gradient 2 |  |
| 9 | -61.5815 | d9 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| surface | K | A4 | A6 |
|---|---|---|---|
| 4 | -0.6915 | -1.8117E-06 | -2.0526E-08 |

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.7552 | -3.3831E-03 | -2.7999E-06 | -3.3556E-09 |
| 1 | 0.4861 | 1.77473 | -3.3842E-03 | -2.7939E-06 | -3.31E-09 |
| 1 | 0.6563 | 1.74728 | -3.3826E-03 | -2.8025E-06 | -3.3751E-09 |
| 2 | 0.5876 | 1.60311 | -3.0614E-04 | 2.1966E-06 | 1.0235E-08 |
| 2 | 0.4861 | 1.61002 | -3.0504E-04 | 2.2092E-06 | 1.041E-08 |
| 2 | 0.6563 | 1.60008 | -3.0661E-04 | 2.1912E-06 | 1.016E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.22 | mm | 0.145 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 67.55 | mm | 0.27 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
