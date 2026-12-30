# Zoom projection lens with field lenses at the panels, 47-73 mm, embodiment 1

- lens: US6273568B1/embodiment-1
- source: US6273568B1
- example: Embodiment 1, tables 1 and 2 in text.md
- type: zoom projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a projector with three liquid crystal panels, by Canon. Behind the prism that joins
the colors stands one field lens in front of each panel. The field lens is the same for all colors.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 5000 from surface 1.
- Stop: not given in the text. Use surface 8. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | d7 | d19 |
|---|---|---|
| 1 | 17.37 | 7.69 |
| 2 | 1.7 | 53.7 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2.5 | 1.51633/64.2 |  |
| 2 | infinity | 0.5 | air |  |
| 3 | 80.315 | 4.2 | 1.49171/57.2 | asphere |
| 4 | 27.681 | 21.82 | air |  |
| 5 | -23.479 | 2 | 1.58144/40.7 |  |
| 6 | 93.974 | 4.31 | 1.80518/25.4 |  |
| 7 | -62.845 | d7 | air |  |
| 8 | 765.392 | 3.02 | 1.60311/60.7 |  |
| 9 | -147.717 | 0.2 | air |  |
| 10 | 43.697 | 5.92 | 1.63854/55.4 |  |
| 11 | -669.85 | 18.96 | air |  |
| 12 | -53.811 | 2.5 | 1.74077/27.8 |  |
| 13 | 44.466 | 0.49 | air |  |
| 14 | 53.002 | 4.2 | 1.51633/64.2 |  |
| 15 | 3748.805 | 1.5 | air |  |
| 16 | 321.561 | 2.95 | 1.49171/57.2 |  |
| 17 | -1057.743 | 3.68 | air | asphere |
| 18 | 96.324 | 10.06 | 1.51633/64.2 |  |
| 19 | -44.771 | d19 | air |  |
| 20 | infinity | 45 | 1.51633/64.2 | prism |
| 21 | infinity | 2 | air |  |
| 22 | 155.62 | 5.22 | 1.51633/64.2 |  |
| 23 | -209.352 | 45.04431 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 8.325 | 3.319E-06 | -1.278E-09 | 4.328E-12 | 0 |
| 17 | 0 | 5.1E-06 | 6.378E-10 | -1.658E-12 | -2.435E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| lateral_1 | image height in red (620 nm) less the one in green (550 nm), for the same point of the screen | position 1, image height 5.625 | 0.004 | mm | 0.001 | printed | Table 3 |
| lateral_2 | image height in red (620 nm) less the one in green (550 nm), for the same point of the screen | position 1, image height 11.25 | 0.008 | mm | 0.0015 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no focal length. The table gives 47.30 and 73.07 mm.
- The distance of the screen is not printed. Proof for the table: for a screen 5 m away the panel
  lies at the same place at both ends of the zoom, within 0.02 mm, and the light on the axis meets
  within 0.003 mm (short end) and 0.14 mm (long end) at F/2.5.
- The object is the screen at 5000 mm. This distance is a choice, see above.
- Color error: the values of Table 3 follow from the table at the short end, with the dispersion of
  usual glass and a stop near surface 8 (red less green: 0.0041, 0.0077, 0.0105 and 0.0123 mm for
  the printed 0.004, 0.008, 0.011 and 0.014). The stop is not printed.
- Embodiments 2 and 3 have the same lens with another field lens (Tables 4 and 6). They are left
  out, because no printed value proves them.
- The table was read by an AI from the text of the patent and traced before it was taken.
