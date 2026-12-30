# Zoom lens with one gradient-glass lens as the main group, embodiment 3

- lens: US6043938A/embodiment-3
- source: US6043938A
- example: Embodiment 3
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
- Stop: surface 13.
- Aperture: see the table.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.99 | 2.69 | 30.75 | 0.3535 | 16.3842 | 2.8787 | 2.4289 | -0.206313 |
| 2 | not given | 2.69 | not given | 7.5689 | 9.1681 | 2.343 | 2.9645 | -0.502985 |
| 3 | 15 | 2.69 | 10.9 | 13.1152 | 3.6225 | 1.7486 | 3.5611 | -1.20689 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.1799 | 1.2 | 1.78472/25.68 |  |
| 2 | 35 | 9.5 | 1.60311/60.64 |  |
| 3 | -232.1086 | 0.15 | air |  |
| 4 | 23.9063 | 5.5088 | 1.62299/58.16 |  |
| 5 | 53.4467 | d5 | air |  |
| 6 | 53.9072 | 0.9 | 1.72916/54.68 |  |
| 7 | 7.8186 | 5.9957 | air |  |
| 8 | -17.4898 | 0.9 | 1.6228/57.05 |  |
| 9 | 23.1558 | 3.7305 | 1.84666/23.78 |  |
| 10 | -60.3016 | d10 | air |  |
| 11 | 504.4068 | 2.0389 | 1.51633/64.14 |  |
| 12 | -94.792 | 1 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 61.8808 | 18.6133 | gradient 1 |  |
| 15 | infinity | d15 | air |  |
| 16 | infinity | 3.6832 | 1.51633/64.14 |  |
| 17 | infinity | d17 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 |
|---|---|---|---|
| 1 | 0.5876 | 1.664 | -3.27E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.99 | mm | 0.02 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 15 | mm | 0.06 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the dispersion of the gradient glass only as V0 and V1 (index change divided by
  the difference between the F and C lines), so the coefficients are listed for the d line only. V0
  = 38.2, V1 = 655.
- The table was read by an AI from the text of the patent and traced before it was taken.
