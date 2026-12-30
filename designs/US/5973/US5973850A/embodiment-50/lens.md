# Zoom lens with one gradient-glass lens, embodiment 50

- lens: US5973850A/embodiment-50
- source: US5973850A
- example: Embodiment 50
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for an electronic still camera. The lens at the stop is made of gradient glass and has
two flat faces. From Olympus.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d7 | d9 |
|---|---|---|---|---|---|---|
| 1 | 6.56 | 3.6 | 30.2 | 11.06493 | 5.81906 | 1.82166 |
| 2 | not given | 4.7 | 18 | 5.95704 | 6.47619 | 6.3305 |
| 3 | 18.91 | 6.2 | 10 | 0.5 | 11.96499 | 6.36121 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.8 | 1.81600/46.62 |  |
| 2 | 5.6195 | 0.4788 | air |  |
| 3 | 6.1296 | 0.9983 | 1.84666/23.78 |  |
| 4 | 11.5281 | d4 | air |  |
| 5 | infinity | 0.5 | air | stop |
| 6 | infinity | 5.9864 | gradient 1 |  |
| 7 | infinity | d7 | air |  |
| 8 | 11.6948 | 0.8 | 1.74077/27.79 |  |
| 9 | 5.7435 | d9 | air |  |
| 10 | 15.2627 | 1.4009 | 1.88300/40.76 |  |
| 11 | -26.2228 | 0.1993 | air |  |
| 12 | infinity | 1.6 | 1.51633/64.14 |  |
| 13 | infinity | 1.6 | 1.51633/64.14 |  |
| 14 | infinity | 0.4 | air |  |
| 15 | infinity | 0.75 | 1.51633/64.14 |  |
| 16 | infinity | 1.1255 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 |
|---|---|---|---|
| 1 | 0.5876 | 1.65 | -9.26E-03 |
| 1 | 0.4861 | 1.66138 | -9.27E-03 |
| 1 | 0.6563 | 1.64512 | -9.2557E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.56 | mm | 0.0262 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 18.91 | mm | 0.0756 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The heading and the table print the middle focal length as 4.71, which is shorter than the short
  end. The table gives 10.785, and the printed image height of 3.5 and half field of 18 degrees
  ask for 10.8. So 4.71 is a misprint and is left out.
- The table was read by an AI from the text of the patent and traced before it was taken.
