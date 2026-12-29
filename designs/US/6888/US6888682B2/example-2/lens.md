# Wide zoom projector lens 20.5 to 39.77 mm, F/2.07 to F/2.9, example 2

- lens: US6888682B2/example-2
- source: US6888682B2
- example: Embodiment 2, Table 2, in text.md
- type: zoom projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 20.5 to 39.77
- f_number: 2.07
- half_field_deg: 32.815
- wavelength_um: 0.5876
- reading: AI

## Description

A wide zoom lens for a projector with a tiny mirror display (DMD), by Pentax. A negative group in
front and a positive group behind move for zooming; a single lens close to the display stays in
place.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2000 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.815 degrees.
- Image plane at the printed distance, the last thickness.

| position | d10 | d20 | focal length | F-number | half field (deg) |
|---|---|---|---|---|---|
| 1 | 26.28 | 38 | 20.5 | 2.07 | 32.815 |
| 2 | 12.77 | 47.57 | 28.07 | 2.39 | 25.15 |
| 3 | 2 | 62.36 | 39.77 | 2.9 | 18.35 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.336 | 1.8 | 1.80420/46.50 |  |
| 2 | 20.47 | 5.37 | air |  |
| 3 | 1395.401 | 4.9 | 1.50914/56.41 | asphere |
| 4 | 4122.679 | 12.8 | air | asphere |
| 5 | -25.058 | 1.5 | 1.49700/81.61 |  |
| 6 | 628.979 | 0.2 | air |  |
| 7 | 68.401 | 3.12 | 1.80518/25.46 |  |
| 8 | -213.323 | 6.57 | air |  |
| 9 | -19.207 | 1.2 | 1.58913/61.25 |  |
| 10 | -24.216 | d10 | air |  |
| 11 | 25.653 | 6.78 | 1.69350/53.54 | asphere |
| 12 | -57.172 | 0.2 | air | asphere |
| 13 | 115.192 | 3.25 | 1.69680/55.46 |  |
| 14 | -78.903 | 1 | 1.59551/39.23 |  |
| 15 | 28.413 | 6.37 | air |  |
| 16 | -26.72 | 2 | 1.67270/32.17 |  |
| 17 | 71.919 | 6.2 | 1.49700/81.61 |  |
| 18 | -27.589 | 0.2 | air |  |
| 19 | -500 | 3.79 | 1.48749/70.45 | asphere |
| 20 | -32.727 | d20 | air | asphere |
| 21 | -100 | 3.5 | 1.83400/37.34 |  |
| 22 | -44 | 0.7 | air |  |
| 23 | infinity | 3 | 1.51680/64.20 | cover glass of the display |
| 24 | infinity | 0.432 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 389.395 | 7.31879E-05 | -1.94798E-07 | 6.63439E-10 | -8.31076E-13 |
| 4 | 18.0617 | 6.5665E-05 | -2.76611E-07 | 1.05738E-09 | -2.7429E-12 |
| 11 | 0.644345 | -4.45869E-06 | -5.0187E-09 | -1.71719E-13 | -2.01427E-14 |
| 12 | -5.26651 | 1.00175E-05 | -3.4776E-09 | 0 | 0 |
| 19 | -100 | 4.08166E-06 | -1.1753E-08 | 1.85982E-10 | -1.62667E-13 |
| 20 | -16.1748 | -3.44867E-05 | 1.99889E-07 | -6.39136E-10 | 1.24645E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_1 | distance from the last surface to the paraxial image | position 1 | 0.432 | mm | 0.07 | printed | bf in the table header |
| image_2 | distance from the last surface to the paraxial image | position 2 | 0.432 | mm | 0.07 | printed | bf in the table header |
| image_3 | distance from the last surface to the paraxial image | position 3 | 0.432 | mm | 0.07 | printed | bf in the table header |

## Printed but not compared

- Focal lengths: they belong to another focus setting, see the notes.
- Curves of the aberration plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The spacings are those for a screen 2 m in front of the lens: Table 3 (example 2) shows that the
  table holds the spacing for 2 m, and in all five examples the image stays at one place over the
  whole zoom range only with the screen at 2 m.
- The printed focal lengths (20.5, 28.07, 39.77) belong to a lens focused on a far screen. With the
  spacings for 2 m the calculated ones are 0.5 to 1.7 % shorter. For a far screen the patent prints
  5.83 for the thickness of surface 8 (6.57 for 2 m, 7.32 for 1 m); with 5.83 the focal lengths are
  within 0.1 % of the printed ones.
- Printed back focal distance: 3.11, counted from the lens in front of the cover glass, with the
  glass counted as air. This leaves 0.432 mm behind the cover glass.
- The patent numbers the surfaces 11 to 42; here they are counted from 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
