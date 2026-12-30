# Zoom lens with gradient glass in several groups, embodiment 1

- lens: US5184251A/embodiment-1
- source: US5184251A
- example: Embodiment 1
- type: zoom lens
- elements: 4
- surfaces: sphere
- materials: radial gradient index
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
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at infinity.
- Stop: surface 5.
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d7 | d9 |
|---|---|---|---|---|---|---|
| 1 | 35 | 4 | 31.6 | 23.975 | 23.543 | 5.51321 |
| 2 | 50 | not given | not given | 9.757 | 12.735 | 26.5491 |
| 3 | 70 | 5.6 | 17.3 | 2 | 1 | 58.7088 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.0646 | 12.0135 | gradient 1 |  |
| 2 | 37.5154 | d2 | air |  |
| 3 | 61.2236 | 10.6035 | gradient 2 |  |
| 4 | 43.414 | 5.8309 | air |  |
| 5 | infinity | 9.063 | air | stop |
| 6 | -27.8354 | 9.5227 | gradient 3 |  |
| 7 | -40.851 | d7 | air |  |
| 8 | -118.2188 | 11.8904 | gradient 4 |  |
| 9 | -90.4256 | d9 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.64769 | 3.9413E-04 | -9.4716E-08 |
| 1 | 0.4861 | 1.66125 | 3.935E-04 | -9.4716E-08 |
| 1 | 0.6563 | 1.64209 | 3.944E-04 | -9.4716E-08 |
| 2 | 0.5876 | 1.72 | -8.3644E-04 | 5.9123E-07 |
| 2 | 0.4861 | 1.73001 | -8.4233E-04 | 5.9123E-07 |
| 2 | 0.6563 | 1.71568 | -8.3391E-04 | 5.9123E-07 |
| 3 | 0.5876 | 1.72 | -1.7112E-03 | 6.5807E-07 |
| 3 | 0.4861 | 1.73001 | -1.7156E-03 | 6.5807E-07 |
| 3 | 0.6563 | 1.71568 | -1.7093E-03 | 6.5807E-07 |
| 4 | 0.5876 | 1.64769 | 5.3381E-04 | -2.6662E-07 |
| 4 | 0.4861 | 1.66125 | 5.3381E-04 | -2.6662E-07 |
| 4 | 0.6563 | 1.64209 | 5.3381E-04 | -2.6662E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35 | mm | 0.14 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 70 | mm | 0.28 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
