# Zoom lens with one gradient-glass lens as the main group, embodiment 6

- lens: US6043938A/embodiment-6
- source: US6043938A
- example: Embodiment 6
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
| 1 | 6.45 | 3.1 | 23.9 | 0.471 | 16.1069 | 2.5167 | 5.8636 | -0.342375 |
| 2 | not given | 3.1 | not given | 6.2415 | 10.5011 | 4.0507 | 6.0204 | -0.537911 |
| 3 | 15 | 3.1 | 9.65 | 13.2751 | 4.8821 | 1.7486 | 6.7845 | -1.30319 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 95.3923 | 1.2 | 1.78472/25.68 |  |
| 2 | 40 | 10 | 1.60311/60.64 |  |
| 3 | -100.9808 | 0.15 | air |  |
| 4 | 30.7373 | 5.7026 | 1.62299/58.16 |  |
| 5 | 87.2528 | d5 | air |  |
| 6 | 76.9405 | 0.9 | 1.72916/54.68 |  |
| 7 | 11.0085 | 5.9957 | air |  |
| 8 | -13.1448 | 0.9 | 1.6228/57.05 |  |
| 9 | 104.6624 | 4.1602 | 1.84666/23.78 |  |
| 10 | -28.8454 | d10 | air |  |
| 11 | 14.1865 | 3.1255 | 1.51633/64.14 |  |
| 12 | 11.3224 | 1 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | -99.9823 | 18.8281 | gradient 1 |  |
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
| f_1 | focal length | position 1 | 6.45 | mm | 0.0258 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 15 | mm | 0.06 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the dispersion of the gradient glass only as V0 and V1 (index change divided by
  the difference between the F and C lines), so the coefficients are listed for the d line only. V0
  = 38.2, V1 = 655.
- The table was read by an AI from the text of the patent and traced before it was taken.
