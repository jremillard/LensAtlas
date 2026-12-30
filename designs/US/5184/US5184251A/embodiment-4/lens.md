# Zoom lens with gradient glass in several groups, embodiment 4

- lens: US5184251A/embodiment-4
- source: US5184251A
- example: Embodiment 4
- type: zoom lens
- elements: 7
- surfaces: sphere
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
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at infinity.
- Stop: surface 7.
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 50 | 4.5 | 24.4 | 22.365 | 24.735 | 10.8796 |
| 2 | 70 | not given | not given | 14.285 | 10.238 | 40.1063 |
| 3 | 100 | 7.8 | 12.15 | 1 | 1 | 74.4849 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.6731 | 12.3896 | gradient 1 |  |
| 2 | 45.3213 | d2 | air |  |
| 3 | 21.8448 | 5.0755 | 1.77250/49.66 |  |
| 4 | 65.6785 | 0.2 | air |  |
| 5 | 14.567 | 1.4 | 1.72825/28.46 |  |
| 6 | 10.7026 | 5.268 | air |  |
| 7 | infinity | 5.0659 | air | stop |
| 8 | -13.0453 | 1.2 | 1.72825/28.46 |  |
| 9 | -204.1648 | 4.0054 | 1.77250/49.66 |  |
| 10 | -14.9002 | 0.2 | air |  |
| 11 | 1067.4048 | 2.9123 | 1.77250/49.66 |  |
| 12 | -51.369 | d12 | air |  |
| 13 | -89638.8974 | 12.5631 | gradient 2 |  |
| 14 | -165.5729 | d14 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.64769 | 2.4138E-04 | 1.4997E-07 |
| 1 | 0.4861 | 1.66108 | 2.4138E-04 | 1.4997E-07 |
| 1 | 0.6563 | 1.64191 | 2.4138E-04 | 1.4997E-07 |
| 2 | 0.5876 | 1.64769 | 6.7578E-04 | 6.8677E-08 |
| 2 | 0.4861 | 1.66108 | 6.7578E-04 | 6.8677E-08 |
| 2 | 0.6563 | 1.64191 | 6.7578E-04 | 6.8677E-08 |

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
