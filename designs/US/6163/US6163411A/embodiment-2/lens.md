# Zoom lens with one gradient-glass lens as the main group, embodiment 2

- lens: US6163411A/embodiment-2
- source: US6163411A
- example: Embodiment 2
- type: zoom lens
- elements: 4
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
| 1 | 4.99 | 2.8 | 24.05 | 1 | 9.4923 |
| 2 | 6.8 | 2.8 | not given | 6.5386 | 7.1101 |
| 3 | 11.45 | 2.8 | 9.95 | 12.7211 | 1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.264 | 1.49 | 1.7725/49.6 |  |
| 2 | 247.0769 | d2 | air |  |
| 3 | -31.6281 | 0.79 | 1.60300/65.44 |  |
| 4 | 9.1245 | d4 | air |  |
| 5 | infinity | 10.484 | gradient 1 | stop |
| 6 | infinity | 0.6 | air |  |
| 7 | infinity | 4.4 | 1.51633/64.1 |  |
| 8 | infinity | 0.9651959 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 |
|---|---|---|---|
| 1 | 0.5876 | 1.65 | -9.26E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.99 | mm | 0.02 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 6.8 | mm | 0.0272 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 11.45 | mm | 0.0458 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the dispersion of the gradient glass only as V0 and V1 (index change divided by
  the difference between the F and C lines), so the coefficients are listed for the d line only. V0
  = 40, V1 = 655.
- The table prints the index of surface 3 as 1.63030. With it the printed focal lengths do not
  follow. 1.60300 with the Abbe number 65.44 is a known glass (S-PHM53), 1.63030 is not. With
  1.60300 they do, so this is taken for a misprint and corrected here.
- The table prints the thickness of surface 6 as 9.6. With it the image would lie inside the plate.
  The printed distance of the image behind the plate (0.9652 mm) asks for 9 mm less. With 0.6 they
  do, so this is taken for a misprint and corrected here.
- The table was read by an AI from the text of the patent and traced before it was taken.
