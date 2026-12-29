# Wide zoom projector lens 20.49 to 34.84 mm, F/2.07 to F/2.82, example 4

- lens: US6888682B2/example-4
- source: US6888682B2
- example: Embodiment 4, Table 5, in text.md
- type: zoom projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 20.49 to 34.84
- f_number: 2.07
- half_field_deg: 32.76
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
- Half field: 32.76 degrees.
- Image plane at the printed distance, the last thickness.

| position | d10 | d20 | focal length | F-number | half field (deg) |
|---|---|---|---|---|---|
| 1 | 17.3 | 38 | 20.49 | 2.07 | 32.76 |
| 2 | 9.04 | 46.46 | 26.54 | 2.39 | 26.335 |
| 3 | 2.37 | 58.07 | 34.84 | 2.82 | 20.715 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.354 | 1.5 | 1.80420/46.50 |  |
| 2 | 19.24 | 4.7 | air |  |
| 3 | -1178.675 | 2.52 | 1.50914/56.41 | asphere |
| 4 | 108.288 | 8.51 | air | asphere |
| 5 | -70.418 | 1.5 | 1.48749/70.45 |  |
| 6 | 56.812 | 3.22 | air |  |
| 7 | 36.686 | 4.21 | 1.80518/25.46 |  |
| 8 | 962.797 | 12.6 | air |  |
| 9 | -22.369 | 1.2 | 1.77250/49.62 | asphere |
| 10 | -45.658 | d10 | air |  |
| 11 | 27.081 | 6 | 1.69350/53.54 | asphere |
| 12 | -59.55 | 0.67 | air | asphere |
| 13 | 29.126 | 3.69 | 1.63854/55.45 |  |
| 14 | 678.818 | 1.03 | 1.71736/29.50 |  |
| 15 | 18.188 | 5.44 | air |  |
| 16 | -25.443 | 1.11 | 1.62588/35.74 |  |
| 17 | -1311.448 | 3.93 | 1.51680/64.20 |  |
| 18 | -26.837 | 1.52 | air | asphere |
| 19 | -102.054 | 4.55 | 1.58913/61.25 |  |
| 20 | -24.384 | d20 | air | asphere |
| 21 | -73.529 | 3.5 | 1.83400/37.34 |  |
| 22 | -37.06 | 0.7 | air |  |
| 23 | infinity | 3 | 1.51680/64.20 | cover glass of the display |
| 24 | infinity | 0.442 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -290.056 | 5.75052E-05 | -1.12235E-07 | 4.18545E-10 | -5.13328E-13 |
| 4 | 686.271 | 3.65126E-05 | -9.17797E-08 | 3.58076E-10 | -1.05402E-12 |
| 9 | -0.312349 | -7.26388E-06 | -2.76078E-08 | -1.28642E-11 | -5.43465E-13 |
| 11 | 0.973726 | -5.38604E-06 | -1.42938E-08 | 2.52059E-12 | -1.27605E-13 |
| 12 | -2.49011 | 9.94834E-06 | -3.61827E-09 | -2.99959E-11 | 9.64089E-14 |
| 18 | -0.695081 | 6.61517E-06 | 2.89296E-08 | -4.92831E-11 | -1.7423E-13 |
| 20 | -17.3255 | -3.38162E-05 | 2.37688E-07 | -8.11852E-10 | 1.82309E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_1 | distance from the last surface to the paraxial image | position 1 | 0.442 | mm | 0.07 | printed | bf in the table header |
| image_2 | distance from the last surface to the paraxial image | position 2 | 0.442 | mm | 0.07 | printed | bf in the table header |
| image_3 | distance from the last surface to the paraxial image | position 3 | 0.442 | mm | 0.07 | printed | bf in the table header |

## Printed but not compared

- Focal lengths: they belong to another focus setting, see the notes.
- Curves of the aberration plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The spacings are those for a screen 2 m in front of the lens: Table 3 (example 2) shows that the
  table holds the spacing for 2 m, and in all five examples the image stays at one place over the
  whole zoom range only with the screen at 2 m.
- The printed focal lengths (20.49, 26.54, 34.84) belong to a lens focused on a far screen. With the
  spacings for 2 m the calculated ones are 0.5 to 1.7 % shorter.
- Printed back focal distance: 3.12, counted from the lens in front of the cover glass, with the
  glass counted as air. This leaves 0.442 mm behind the cover glass.
- The patent numbers the surfaces 11 to 42; here they are counted from 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
