# Wide-angle zoom lens with gradient glass, first group negative, example 4

- lens: US4907866A/example-4
- source: US4907866A
- example: Example 4
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a 35 mm camera that starts at a wide angle. The front group is negative, the next
one positive, and their distance shrinks for long focal lengths. One lens is made of gradient glass,
whose index changes with the distance from the axis or along it. This saves lenses. The table is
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

| position | focal length | F-number | half field (deg) | d6 | d11 | d16 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 100 | 4 | 36.8 | 139.78 | 10.89 | 37.27 | 172.727 |
| 2 | 171 | 4 | not given | 54.43 | 32.06 | 21.94 | 198.788 |
| 3 | 287 | 4 | 14.65 | 10.5 | 58.73 | 2.5 | 242.126 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 177.986 | 4.71 | gradient 1 |  |
| 2 | 99.569 | 30.58 | air |  |
| 3 | -1404.275 | 5.16 | 1.71300/53.8 |  |
| 4 | 117.71 | 9.34 | air |  |
| 5 | 122.243 | 12.28 | 1.80518/25.4 |  |
| 6 | 195.281 | d6 | air |  |
| 7 | 154.012 | 3.53 | 1.80518/25.4 |  |
| 8 | 79.887 | 22.54 | 1.62299/58.2 |  |
| 9 | -309.07 | 1.6 | air |  |
| 10 | 117.912 | 13.58 | 1.62299/58.2 |  |
| 11 | 1976.958 | d11 | air |  |
| 12 | 493.901 | 13.83 | 1.74077/27.8 |  |
| 13 | -67.733 | 3.47 | 1.77250/49.6 |  |
| 14 | 130.479 | 10.44 | air |  |
| 15 | -115.002 | 4.09 | 1.62299/58.2 |  |
| 16 | 482.241 | d16 | air |  |
| 17 | -3571.624 | 11.95 | 1.71300/53.8 |  |
| 18 | -129.192 | 1.84 | air |  |
| 19 | -2335.447 | 3.25 | 1.80518/25.4 |  |
| 20 | 104.135 | 25.87 | 1.51633/64.1 |  |
| 21 | -267.983 | 1.64 | air |  |
| 22 | 268.367 | 14.26 | 1.62299/58.2 |  |
| 23 | -399.312 | d23 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 | N4 |
|---|---|---|---|---|---|---|
| 1 | 0.5876 | 1.60311 | -4.27443E-06 | -1.46649E-09 | 1.94216E-13 | -1.74743E-17 |
| 1 | 0.4358 | 1.61539 | -2.78146E-06 | -1.86272E-09 | 2.20268E-13 | -1.64317E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 171 | mm | 0.684 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 287 | mm | 1.15 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are for a focal length of 100 at the short end, as in the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
