# Wide zoom projector lens 20.46 to 34.78 mm, F/2.07 to F/2.8, example 3

- lens: US6888682B2/example-3
- source: US6888682B2
- example: Embodiment 3, Table 4, in text.md
- type: zoom projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 20.46 to 34.78
- f_number: 2.07
- half_field_deg: 32.67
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
- Half field: 32.67 degrees.
- Image plane at the printed distance, the last thickness.

| position | d9 | d19 | focal length | F-number | half field (deg) |
|---|---|---|---|---|---|
| 1 | 17.87 | 38 | 20.46 | 2.07 | 32.67 |
| 2 | 8.52 | 47.48 | 27.1 | 2.41 | 25.845 |
| 3 | 2.16 | 58.44 | 34.78 | 2.8 | 20.735 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.293 | 2 | 1.80610/33.27 |  |
| 2 | 19.757 | 5 | air |  |
| 3 | 360.804 | 4.43 | 1.50914/56.41 | asphere |
| 4 | 74.067 | 15.05 | air | asphere |
| 5 | -23.402 | 1.5 | 1.49700/81.61 |  |
| 6 | 32.513 | 4.19 | 1.80518/25.46 |  |
| 7 | -141.071 | 4.95 | air |  |
| 8 | -17.318 | 2.5 | 1.80518/25.46 |  |
| 9 | -22.631 | d9 | air |  |
| 10 | 28.534 | 6.08 | 1.66910/55.40 | asphere |
| 11 | -68.651 | 4 | air | asphere |
| 12 | 51.012 | 2.8 | 1.69680/55.46 |  |
| 13 | 145.297 | 1.89 | 1.80518/25.46 |  |
| 14 | 35.542 | 4 | air |  |
| 15 | -46.619 | 1 | 1.80610/33.27 |  |
| 16 | 42.19 | 6 | 1.48749/70.45 |  |
| 17 | -31.395 | 0.1 | air | asphere |
| 18 | 149.021 | 4.3 | 1.51760/63.50 |  |
| 19 | -35.92 | d19 | air | asphere |
| 20 | -100 | 3.5 | 1.83400/37.34 |  |
| 21 | -42.443 | 0.7 | air |  |
| 22 | infinity | 3 | 1.51680/64.20 | cover glass of the display |
| 23 | infinity | 0.442 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -63284.3 | 1.14298E-04 | -3.93675E-07 | 1.23347E-09 | -1.82823E-12 |
| 4 | 38.9146 | 1.08471E-04 | -4.47785E-07 | 1.29272E-09 | -2.60624E-12 |
| 10 | 0.405991 | -8.52607E-06 | -1.63933E-08 | 2.40787E-11 | -1.38186E-13 |
| 11 | -3.65067 | 8.01662E-06 | -1.19792E-08 | 0 | 0 |
| 17 | -0.695081 | 6.61517E-06 | 2.89296E-08 | -4.92831E-11 | -1.7423E-13 |
| 19 | -16.1748 | -3.44867E-05 | 1.99889E-07 | -6.39136E-10 | 1.24645E-12 |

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

- Misprint: for the lens at surface 8 the patent prints the index 1.50518 with the Abbe number
  25.46. No glass is like that; 25.46 belongs to 1.80518, the glass of another lens in the same
  table. With 1.50518 the image moves by 6 mm over the zoom range; with 1.80518 it stays within 0.01
  mm, and conditions (1) and (2) of Table 7 (0.86 and 0.37) come out right.
- The spacings are those for a screen 2 m in front of the lens: Table 3 (example 2) shows that the
  table holds the spacing for 2 m, and in all five examples the image stays at one place over the
  whole zoom range only with the screen at 2 m.
- The printed focal lengths (20.46, 27.1, 34.78) belong to a lens focused on a far screen. With the
  spacings for 2 m the calculated ones are 0.5 to 1.7 % shorter.
- Printed back focal distance: 3.12, counted from the lens in front of the cover glass, with the
  glass counted as air. This leaves 0.442 mm behind the cover glass.
- The patent numbers the surfaces 11 to 42; here they are counted from 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
