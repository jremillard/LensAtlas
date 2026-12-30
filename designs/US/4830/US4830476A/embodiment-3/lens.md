# Compact two-group zoom lens with gradient glass, embodiment 3

- lens: US4830476A/embodiment-3
- source: US4830476A
- example: Embodiment 3
- type: zoom lens
- elements: 4
- surfaces: sphere
- materials: radial gradient index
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
| 1 | 41.3 | 4.5 | 13.316 | 8.87197 |
| 2 | 78.5 | 5.6 | 3.149 | 44.8077 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 108.2564 | 2.5953 | gradient 1 |  |
| 2 | 46.6528 | 12.1118 | air |  |
| 3 | 44.6857 | 5.6096 | gradient 2 |  |
| 4 | -23.1349 | 1.6366 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | -33.6022 | 4.5435 | gradient 3 |  |
| 7 | -19.4739 | 5.7735 | air |  |
| 8 | -13.1676 | 2.8055 | gradient 4 |  |
| 9 | -71.0071 | d9 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.62374 | -6.7475E-04 | 7.8121E-06 |
| 1 | 0.4358 | 1.64049 | -6.6136E-04 | 7.9671E-06 |
| 2 | 0.5876 | 1.497 | -3.4604E-04 | -1.5868E-06 |
| 2 | 0.4358 | 1.5045 | -3.3426E-04 | -1.4092E-06 |
| 3 | 0.5876 | 1.85026 | 7.7913E-04 | 1.3974E-06 |
| 3 | 0.4358 | 1.8845 | 7.8921E-04 | 1.75E-06 |
| 4 | 0.5876 | 1.8061 | -4.2678E-05 | -9.2198E-07 |
| 4 | 0.4358 | 1.83115 | -4.0329E-05 | -9.4702E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 41.3 | mm | 0.165 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 78.5 | mm | 0.314 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
