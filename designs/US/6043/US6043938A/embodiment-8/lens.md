# Zoom lens with one gradient-glass lens as the main group, embodiment 8

- lens: US6043938A/embodiment-8
- source: US6043938A
- example: Embodiment 8
- type: zoom lens
- elements: 9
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

| position | focal length | F-number | half field (deg) | d5 | d10 | d11 | d15 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.86 | 2.64 | 21.55 | 0.5537 | 20.773 | 2.28 | 0.9778 | -0.361356 |
| 2 | not given | 2.64 | not given | 5.1431 | 15.6073 | 4.7825 | 1.0835 | -0.521299 |
| 3 | 15 | 2.64 | 8.35 | 13.6255 | 13.5928 | 1.7486 | 1.2972 | -1.18113 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 133.8893 | 1.2 | 1.78472/25.68 |  |
| 2 | 40 | 10 | 1.60311/60.64 |  |
| 3 | -80.0512 | 0.15 | air |  |
| 4 | 33.0048 | 5.9105 | 1.62299/58.16 |  |
| 5 | 113.6187 | d5 | air |  |
| 6 | 17.2927 | 0.9 | 1.72916/54.68 |  |
| 7 | 9.3763 | 5.9957 | air |  |
| 8 | -13.9796 | 0.9 | 1.6228/57.05 |  |
| 9 | 16.3628 | 4.4692 | 1.84666/23.78 |  |
| 10 | -126.6084 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 56.6143 | 18.6614 | gradient 1 |  |
| 13 | infinity | 0.6518 | air |  |
| 14 | 49.8489 | 3.3021 | 1.51633/64.14 |  |
| 15 | 12.744 | d15 | air |  |
| 16 | infinity | 1.6832 | 1.51633/64.14 |  |
| 17 | infinity | d17 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 |
|---|---|---|---|
| 1 | 0.5876 | 1.664 | -3.27E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.86 | mm | 0.0274 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 15 | mm | 0.06 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the dispersion of the gradient glass only as V0 and V1 (index change divided by
  the difference between the F and C lines), so the coefficients are listed for the d line only. V0
  = 38.2, V1 = 655.
- The table was read by an AI from the text of the patent and traced before it was taken.
