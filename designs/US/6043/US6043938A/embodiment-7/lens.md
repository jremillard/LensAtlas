# Zoom lens with one gradient-glass lens as the main group, embodiment 7

- lens: US6043938A/embodiment-7
- source: US6043938A
- example: Embodiment 7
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
| 1 | 6.57 | 3.16 | 22.8 | 0.5553 | 15.9521 | 2.3579 | 3.6317 | -0.342529 |
| 2 | not given | 3.16 | not given | 5.6814 | 10.9605 | 5.6219 | 3.8748 | -0.526031 |
| 3 | 15 | 3.16 | 8.95 | 13.3457 | 7.4379 | 1.7486 | 4.2822 | -1.23364 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 142.4848 | 1.2 | 1.78472/25.68 |  |
| 2 | 40 | 10 | 1.60311/60.64 |  |
| 3 | -76.0459 | 0.15 | air |  |
| 4 | 30.1133 | 5.866 | 1.62299/58.16 |  |
| 5 | 90.4315 | d5 | air |  |
| 6 | 20.2659 | 0.9 | 1.72916/54.68 |  |
| 7 | 9.2698 | 5.9957 | air |  |
| 8 | -11.957 | 0.9 | 1.6228/57.05 |  |
| 9 | 19.469 | 4.4828 | 1.84666/23.78 |  |
| 10 | -72.0005 | d10 | air |  |
| 11 | 68.554 | 3.8892 | 1.51633/64.14 |  |
| 12 | -269.34 | 1 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | infinity | 18.6065 | gradient 1 |  |
| 15 | 67.8745 | d15 | air |  |
| 16 | infinity | 3.6832 | 1.51633/64.14 |  |
| 17 | infinity | d17 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 |
|---|---|---|---|
| 1 | 0.5876 | 1.664 | -3.27E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.57 | mm | 0.0263 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 15 | mm | 0.06 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the dispersion of the gradient glass only as V0 and V1 (index change divided by
  the difference between the F and C lines), so the coefficients are listed for the d line only. V0
  = 38.2, V1 = 655.
- The table prints the radius of surface 10 as 72.0005. With it the focal lengths come out 13 to 20
  % too short. All sister embodiments with this kind of front group have a negative radius here.
  With -72.0005 they do, so this is taken for a misprint and corrected here.
- The table was read by an AI from the text of the patent and traced before it was taken.
