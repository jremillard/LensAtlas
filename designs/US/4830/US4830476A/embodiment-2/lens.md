# Compact two-group zoom lens with gradient glass, embodiment 2

- lens: US4830476A/embodiment-2
- source: US4830476A
- example: Embodiment 2
- type: zoom lens
- elements: 4
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 2
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a compact 35 mm camera. The front group is positive, the rear group negative, and
only four lenses are used. Three of them are made of gradient glass whose index changes with the
distance from the axis. From Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at infinity.
- Stop: surface 5.
- Aperture: see the table.
- Field: not given in the text.
- Wavelengths: 0.4358, 0.5876 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d9 |
|---|---|---|---|---|
| 1 | 41.2 | 4.5 | 13.659 | 8.93319 |
| 2 | 78.5 | 5.6 | 3.547 | 46.1229 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 99.7737 | 2.6022 | gradient 1 |  |
| 2 | 44.1605 | 12.1839 | air |  |
| 3 | 50.5409 | 5.8408 | gradient 2 |  |
| 4 | -23.4578 | 1.0057 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | -38.1819 | 4.2526 | gradient 3 |  |
| 7 | -21.5636 | 5.8939 | air |  |
| 8 | -14.2122 | 4.0087 | 1.83400 |  |
| 9 | -76.6179 | d9 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.8061 | -8.038E-04 | 8.7536E-06 |
| 1 | 0.4358 | 1.83115 | -7.8669E-04 | 8.8601E-06 |
| 2 | 0.5876 | 1.54771 | -3.3509E-04 | -1.1848E-06 |
| 2 | 0.4358 | 1.55843 | -3.2248E-04 | -9.6586E-07 |
| 3 | 0.5876 | 1.85026 | 8.2798E-04 | 3.3922E-07 |
| 3 | 0.4358 | 1.8845 | 8.3868E-04 | 6.5217E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 41.2 | mm | 0.165 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 78.5 | mm | 0.314 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
