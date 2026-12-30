# Two-group zoom lens with gradient glass, embodiment 2

- lens: US4976521A/embodiment-2
- source: US4976521A
- example: Embodiment 2
- type: zoom lens
- elements: 3
- surfaces: sphere
- materials: radial gradient index, model glass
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
| 1 | 9.5 | 2.8 | 24 | 31.34 | 4.231 | 5.106 |
| 2 | 12 | not given | not given | 19.367 | 3.153 | 6.184 |
| 3 | 19 | 3.3 | 12.5 | 4.115 | 0.132 | 9.205 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.4945 | 2.5444 | gradient 1 |  |
| 2 | 22.365 | d2 | air |  |
| 3 | infinity | d3 | air | stop |
| 4 | 20.9069 | 15.7046 | gradient 2 |  |
| 5 | -15.8097 | d5 | air |  |
| 6 | infinity | 15.5 | 1.51633/64.15 |  |
| 7 | infinity | 0.006323797 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.60342 | 3E-03 | -6.4816E-06 | 0 |
| 1 | 0.4861 | 1.61462 | 2.958E-03 | -6.4821E-06 | 0 |
| 1 | 0.6563 | 1.59875 | 3.018E-03 | -6.4814E-06 | 0 |
| 2 | 0.5876 | 1.697 | 6.9498E-05 | 6.6135E-06 | -6.2149E-08 |
| 2 | 0.4861 | 1.70705 | 1.0425E-04 | 6.613E-06 | -6.273E-08 |
| 2 | 0.6563 | 1.69268 | 5.4606E-05 | 6.6137E-06 | -6.19E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.5 | mm | 0.038 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 12 | mm | 0.048 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 19 | mm | 0.076 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
