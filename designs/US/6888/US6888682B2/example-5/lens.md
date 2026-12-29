# Wide zoom projector lens 20.5 to 34.85 mm, F/2.07 to F/2.78, example 5

- lens: US6888682B2/example-5
- source: US6888682B2
- example: Embodiment 5, Table 6, in text.md
- type: zoom projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 20.5 to 34.85
- f_number: 2.07
- half_field_deg: 32.715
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
- Half field: 32.715 degrees.
- Image plane at the printed distance, the last thickness.

| position | d9 | d19 | focal length | F-number | half field (deg) |
|---|---|---|---|---|---|
| 1 | 19.42 | 38 | 20.5 | 2.07 | 32.715 |
| 2 | 9.15 | 47.01 | 27.13 | 2.4 | 25.865 |
| 3 | 2.1 | 57.52 | 34.85 | 2.78 | 20.71 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.961 | 1.55 | 1.80518/25.46 |  |
| 2 | 20.813 | 4.23 | air |  |
| 3 | 136.815 | 6.91 | 1.58300/30.05 | asphere |
| 4 | 446.191 | 13.38 | air | asphere |
| 5 | -26.652 | 2.24 | 1.49700/81.61 |  |
| 6 | 30.659 | 6.46 | 1.80518/25.46 |  |
| 7 | -527.77 | 5.35 | air |  |
| 8 | -16.675 | 2.26 | 1.50914/56.41 | asphere |
| 9 | -21.684 | d9 | air |  |
| 10 | 27.149 | 6.2 | 1.70154/41.15 | asphere |
| 11 | -102.364 | 2.44 | air | asphere |
| 12 | 57.409 | 4.06 | 1.60311/60.69 |  |
| 13 | -67.042 | 1 | 1.64769/33.84 |  |
| 14 | 43.478 | 3.77 | air |  |
| 15 | -44.87 | 2 | 1.76182/26.61 |  |
| 16 | 30.491 | 6.22 | 1.51680/64.20 |  |
| 17 | -40.047 | 0.1 | air |  |
| 18 | 248.74 | 3.8 | 1.51680/64.20 |  |
| 19 | -35.989 | d19 | air | asphere |
| 20 | -100 | 3.5 | 1.83400/37.34 |  |
| 21 | -41.926 | 0.7 | air |  |
| 22 | infinity | 3 | 1.51680/64.20 | cover glass of the display |
| 23 | infinity | 0.432 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -290.056 | 5.75052E-05 | -1.12235E-07 | 4.18545E-10 | -5.13328E-13 |
| 4 | 686.271 | 3.65126E-05 | -9.17797E-08 | 3.58076E-10 | -1.05402E-12 |
| 8 | -0.312349 | -7.26388E-06 | -2.76078E-08 | -1.28642E-11 | -5.43465E-13 |
| 10 | 0.973726 | -5.38604E-06 | -1.42938E-08 | 2.52059E-12 | -1.27605E-13 |
| 11 | -2.49011 | 9.94834E-06 | -3.61827E-09 | -2.99959E-11 | 9.64089E-14 |
| 19 | -17.3255 | -3.38162E-05 | 2.37688E-07 | -8.11852E-10 | 1.82309E-12 |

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
- The printed focal lengths (20.5, 27.13, 34.85) belong to a lens focused on a far screen. With the
  spacings for 2 m the calculated ones are 0.5 to 1.7 % shorter.
- Printed back focal distance: 3.11, counted from the lens in front of the cover glass, with the
  glass counted as air. This leaves 0.432 mm behind the cover glass.
- The patent numbers the surfaces 11 to 42; here they are counted from 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
