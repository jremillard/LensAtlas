# Compact two-group zoom lens with gradient glass, example 4

- lens: US5054898A/example-4
- source: US5054898A
- example: Example 4
- type: zoom lens
- elements: 5
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a compact camera with a positive front group and a negative rear group. The first
lens is made of gradient glass, whose index changes with the distance from the axis. The table is
scaled to a focal length of 100 at the wide end. From Canon.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.4358, 0.5876 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 |
|---|---|---|---|---|---|
| 1 | 100 | 4.5 | 28.4 | 33.8 | 16.8792 |
| 2 | 125 | not given | not given | 19.4 | 45.8708 |
| 3 | 150 | 5.6 | 19.85 | 9.7 | 75.1718 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.929 | 6.87 | gradient 1 |  |
| 2 | 125.57 | 5.85 | air |  |
| 3 | -101.074 | 7.88 | 1.71736/29.5 |  |
| 4 | 268.591 | 9.52 | air |  |
| 5 | 495.805 | 3.75 | 1.69680/56.5 |  |
| 6 | -48.717 | d6 | air |  |
| 7 | 159.933 | 5 | 1.60311/60.7 |  |
| 8 | 97.42 | 22.79 | air |  |
| 9 | -38.692 | 3.75 | 1.61800/63.4 |  |
| 10 | -82.971 | d10 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.7725 | -2.00139E-04 | 5.03496E-08 | 3.40355E-10 |
| 1 | 0.4358 | 1.79193 | -2.00139E-04 | 5.03496E-08 | 3.40355E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 125 | mm | 0.5 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 150 | mm | 0.6 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the radius of surface 9 as -33.692. With it the focal lengths would be 5 to 22 %
  too long. With -38.692 all three come out within 0.11 %, so this is used.
- Lengths are for a focal length of 100 at the short end, as in the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
