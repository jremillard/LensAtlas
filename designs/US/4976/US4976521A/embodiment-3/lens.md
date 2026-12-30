# Two-group zoom lens with gradient glass, embodiment 3

- lens: US4976521A/embodiment-3
- source: US4976521A
- example: Embodiment 3
- type: zoom lens
- elements: 2
- surfaces: sphere
- materials: radial gradient index
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A short zoom lens with a negative front group and a positive rear group, for a small image format
such as a video camera. The front group is a single lens of gradient glass in most embodiments;
without the gradient it would color the picture. From Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at infinity.
- Stop: surface 3.
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d3 | d5 |
|---|---|---|---|---|---|---|
| 1 | 12 | 2.6 | 18.5 | 11.304 | 21.645 | 27.3112 |
| 2 | 20.5 | not given | not given | 0.786 | 15.106 | 33.8509 |
| 3 | 36 | 5.4 | 6.5 | 2.343 | 3.181 | 45.7761 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9000 | 3.0005 | gradient 1 |  |
| 2 | -9000 | d2 | air |  |
| 3 | infinity | d3 | air | stop |
| 4 | -9000 | 5.0284 | gradient 2 |  |
| 5 | 9000 | d5 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 | N4 |
|---|---|---|---|---|---|---|
| 1 | 0.5876 | 1.5927 | 6.5208E-03 | 4.4466E-07 | 2.0399E-08 | -2.9211E-09 |
| 1 | 0.4861 | 1.60459 | 6.5331E-03 | 4.4466E-07 | 2.0399E-08 | -2.9211E-09 |
| 1 | 0.6563 | 1.5878 | 6.5156E-03 | 4.4466E-07 | 2.0399E-08 | -2.9211E-09 |
| 2 | 0.5876 | 1.80518 | -5.2463E-03 | 1.0666E-06 | -2.4294E-09 | 5.2504E-11 |
| 2 | 0.4861 | 1.82775 | -5.2498E-03 | 1.0666E-06 | -2.4294E-09 | 5.2504E-11 |
| 2 | 0.6563 | 1.79609 | -5.2448E-03 | 1.0666E-06 | -2.4294E-09 | 5.2504E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12 | mm | 0.048 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 20.5 | mm | 0.082 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 36 | mm | 0.144 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
