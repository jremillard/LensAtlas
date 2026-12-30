# Zoom lens with one gradient-glass lens as the main group, embodiment 3

- lens: US6163411A/embodiment-3
- source: US6163411A
- example: Embodiment 3
- type: zoom lens
- elements: 3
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
- Stop: surface 5.
- Aperture: see the table.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d4 |
|---|---|---|---|---|---|
| 1 | 3.62 | 2 | 24.05 | 0.7 | 13.3 |
| 2 | 5.7 | 2 | not given | 7.6852 | 8.9037 |
| 3 | 9.06 | 2 | 9.5 | 12.2 | 1.8 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.5111 | 1.8 | 1.51633/64.1 |  |
| 2 | 135.8978 | d2 | air |  |
| 3 | 115.6697 | 0.6 | 1.51633/64.1 |  |
| 4 | 5.9272 | d4 | air |  |
| 5 | infinity | 16.5064 | gradient 1 | stop |
| 6 | infinity | -3.7431e-06 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 |
|---|---|---|---|
| 1 | 0.5876 | 1.664 | -9.26E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.62 | mm | 0.0145 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 5.7 | mm | 0.0228 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 9.06 | mm | 0.0362 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the dispersion of the gradient glass only as V0 and V1 (index change divided by
  the difference between the F and C lines), so the coefficients are listed for the d line only. V0
  = 38.2, V1 = 655.
- The table was read by an AI from the text of the patent and traced before it was taken.
