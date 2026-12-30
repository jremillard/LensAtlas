# Zoom lens with one gradient-glass lens as the main group, embodiment 4

- lens: US6163411A/embodiment-4
- source: US6163411A
- example: Embodiment 4
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A small zoom lens. A single thick lens of gradient glass does the work of the whole imaging group.
From Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at infinity.
- Stop: surface 11.
- Aperture: see the table.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 2.6 | 2.8 | 33.5 | 0.6 | 15.0184 | 1.2419 |
| 2 | 8.2 | 2.8 | not given | 9.033 | 5.8274 | 2 |
| 3 | 26 | 2.8 | 3.6 | 15.1161 | 1.4599 | 0.2842 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.6344 | 0.6 | 1.80518/25.42 |  |
| 2 | 17.2935 | 4.8 | 1.60311/60.64 |  |
| 3 | -839.5322 | 0.1 | air |  |
| 4 | 14.4574 | 2.8 | 1.65160/58.55 |  |
| 5 | 29.968 | d5 | air |  |
| 6 | 35.5729 | 0.6 | 1.80400/46.57 |  |
| 7 | 4.316 | 2.8 | air |  |
| 8 | -19.8163 | 0.6 | 1.65160/58.55 |  |
| 9 | 4.8092 | 2.6 | 1.80518/25.42 |  |
| 10 | 64.4091 | d10 | air |  |
| 11 | infinity | 9.9627 | gradient 1 | stop |
| 12 | infinity | d12 | air |  |
| 13 | infinity | 4 | 1.51633/64.14 |  |
| 14 | infinity | 1.228814 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.664 | -9.26E-03 | 1E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.6 | mm | 0.0104 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 8.2 | mm | 0.0328 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 26 | mm | 0.104 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the dispersion of the gradient glass only as V0 and V1 (index change divided by
  the difference between the F and C lines), so the coefficients are listed for the d line only. V0
  = 38.2, V1 = 655.
- The table was read by an AI from the text of the patent and traced before it was taken.
