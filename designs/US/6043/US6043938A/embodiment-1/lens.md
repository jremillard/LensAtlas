# Zoom lens with one gradient-glass lens as the main group, embodiment 1

- lens: US6043938A/embodiment-1
- source: US6043938A
- example: Embodiment 1
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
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
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at infinity.
- Stop: surface 8.
- Aperture: see the table.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d7 | d8 | d10 | d12 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.18 | 2.8 | 38.25 | 0.8 | 19.1921 | 1.9033 | 5.2094 | 0.0060377 |
| 2 | not given | 2.8 | not given | 9.1718 | 10.8203 | 1.3162 | 5.7965 | 0.00915344 |
| 3 | 14.34 | 2.8 | 12.8 | 19.4101 | 0.582 | 0.1 | 7.012 | 0.0179189 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.3456 | 2.7602 | 1.6516/58.55 |  |
| 2 | 142.0836 | d2 | air | asphere |
| 3 | -504.9004 | 0.8358 | 1.48749/70.23 |  |
| 4 | 9 | 4.4 | air |  |
| 5 | -16.2652 | 0.5 | 1.48749/70.23 |  |
| 6 | 79.3856 | 1.85 | 1.90135/31.55 |  |
| 7 | -59.2724 | d7 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | infinity | 15.6874 | gradient 1 |  |
| 10 | 117.4158 | d10 | air |  |
| 11 | infinity | 3 | 1.51633/64.14 |  |
| 12 | infinity | d12 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | 0.989 | 3.52E-06 | 2.46E-09 |

| gradient | wavelength (um) | N0 | N1 |
|---|---|---|---|
| 1 | 0.5876 | 1.65 | -3.96E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.18 | mm | 0.06 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 14.34 | mm | 0.06 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the dispersion of the gradient glass only as V0 and V1 (index change divided by
  the difference between the F and C lines), so the coefficients are listed for the d line only. V0
  = 40, V1 = 650.
- The focal length at the long end comes out 0.41 % above the printed value. The tolerance allows
  for this.
- The table was read by an AI from the text of the patent and traced before it was taken.
