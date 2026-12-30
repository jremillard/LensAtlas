# Zoom lens with one gradient-glass lens as the main group, embodiment 4

- lens: US6043938A/embodiment-4
- source: US6043938A
- example: Embodiment 4
- type: zoom lens
- elements: 3
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for an electronic camera. A single thick lens of gradient glass does the work of the
whole imaging group. From Olympus.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d3 | d5 |
|---|---|---|---|---|---|---|
| 1 | 3.99 | 2.83 | 31.85 | 8.1858 | 0.298 | 4.7619 |
| 2 | not given | 2.83 | not given | 3.3781 | 1.2182 | 5.5867 |
| 3 | 7.6 | 2.83 | 15.3 | 1 | 0 | 7.0375 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -12.6469 | 0.6 | 1.51633/64.14 |  |
| 2 | 8.8515 | d2 | air |  |
| 3 | infinity | d3 | air | stop |
| 4 | infinity | 9.2151 | gradient 1 |  |
| 5 | -27.9113 | d5 | air |  |
| 6 | infinity | 2 | 1.51633/64.14 |  |
| 7 | infinity | -6.4034e-06 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 |
|---|---|---|---|
| 1 | 0.5876 | 1.664 | -9.26E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.99 | mm | 0.016 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 7.6 | mm | 0.0304 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the dispersion of the gradient glass only as V0 and V1 (index change divided by
  the difference between the F and C lines), so the coefficients are listed for the d line only. V0
  = 38.2, V1 = 655.
- The table was read by an AI from the text of the patent and traced before it was taken.
