# Zoom lens with one gradient-glass lens as the main group, embodiment 2

- lens: US6043938A/embodiment-2
- source: US6043938A
- example: Embodiment 2
- type: zoom lens
- elements: 8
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
- Stop: surface 11.
- Aperture: see the table.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d11 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 5.19 | 2.77 | 32.1 | 0.338 | 18.6459 | 2.4831 | 3.3816 |
| 2 | not given | 2.77 | not given | 6.9875 | 11.9969 | 2.0913 | 3.7727 |
| 3 | 16.1 | 2.77 | 11.45 | 13.3844 | 5.5999 | 1.9841 | 3.8573 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.3861 | 1.2 | 1.78472/25.68 |  |
| 2 | 26.0117 | 8.0215 | 1.60311/60.64 |  |
| 3 | 275.8173 | 0.15 | air |  |
| 4 | 20.3717 | 4.0235 | 1.58313/59.38 |  |
| 5 | 37.5401 | d5 | air |  |
| 6 | 33.1926 | 0.9 | 1.72916/54.68 |  |
| 7 | 7.936 | 5.9863 | air |  |
| 8 | -26.615 | 0.9 | 1.6228/57.05 |  |
| 9 | 12.7367 | 3.3575 | 1.84666/23.78 |  |
| 10 | 58.1261 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 43.7702 | 17.6997 | gradient 1 |  |
| 13 | infinity | d13 | air |  |
| 14 | infinity | 3.6832 | 1.51633/64.14 |  |
| 15 | infinity | -0.0162965 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 |
|---|---|---|---|
| 1 | 0.5876 | 1.664 | -3.27E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.19 | mm | 0.0208 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 16.1 | mm | 0.0644 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the dispersion of the gradient glass only as V0 and V1 (index change divided by
  the difference between the F and C lines), so the coefficients are listed for the d line only. V0
  = 38.2, V1 = 655.
- The table was read by an AI from the text of the patent and traced before it was taken.
