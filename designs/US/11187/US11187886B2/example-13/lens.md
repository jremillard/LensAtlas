# Stereo endoscope objective, 10 elements, focus from 35.1 to 76.7 mm

- lens: US11187886B2/example-13
- source: US11187886B2
- example: Example 13, table 13 in text.md
- type: endoscope objective
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

An objective for the tip of a stereo endoscope by Olympus. Two front units side by side look through
one common rear unit onto one image sensor. A moving lens sets the focus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 8.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | object distance | d8 | d10 |
|---|---|---|---|
| 1 | 76.7 | 0.25 | 0.92 |
| 2 | 35.1 | 1.03 | 0.14 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.55 | 1.76823 / 72.24 | cover glass |
| 2 | infinity | 0.33 | air |  |
| 3 | -18.428 | 0.38 | 1.88300 / 40.77 | asphere |
| 4 | 2.363 | 0.49 | air | asphere |
| 5 | 17.095 | 3.68 | 1.70000 / 48.08 |  |
| 6 | -1.624 | 0.33 | 2.00330 / 28.27 |  |
| 7 | -2.396 | 0.03 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | -2.684 | 0.33 | 1.49700 / 81.55 | asphere |
| 10 | -3.828 | d10 | air | asphere |
| 11 | 5.641 | 1.53 | 1.74400 / 44.79 |  |
| 12 | 23.676 | 0.74 | air |  |
| 13 | 5.152 | 1.86 | 1.43875 / 94.95 |  |
| 14 | -18.372 | 0.01 | 1.56602 / 60.67 |  |
| 15 | -18.372 | 0.38 | 1.89286 / 20.36 |  |
| 16 | 8.204 | 0.54 | air |  |
| 17 | 4.365 | 2.74 | 1.43875 / 94.95 |  |
| 18 | -3.838 | 0.38 | 1.72047 / 34.71 |  |
| 19 | -326.434 | 0.06 | air |  |
| 20 | infinity | 0.44 | 1.51633 / 64.14 | filter or cover glass |
| 21 | infinity | 0.02 | 1.51187 / 64.06 | filter or cover glass |
| 22 | infinity | 0.44 | 1.51009 / 63.64 | filter or cover glass |
| 23 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 2.43369E-02 | -1.34085E-02 | 3.94655E-03 | -4.86397E-04 |
| 4 | -5.822 | 9.98146E-02 | -2.60925E-02 | 8.90267E-03 | 0 |
| 9 | 0 | 5.16699E-02 | -6.21727E-03 | 8.79883E-04 | 0 |
| 10 | 0 | 4.35782E-02 | -4.69431E-03 | 4.4111E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0 | mm | 0.05 | printed | last thickness of the lens table in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0 | mm | 0.05 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- No focal length, F-number or field is printed. The image falls on the printed plane at both object
  distances. The table of the conditions at the end has ratios of group focal lengths: see
  [text.md](../text.md).

## Notes

- The table is for one of the two channels, left and right, that give the depth in the picture. The
  patent moves the axis of the front unit (the lenses in front of the stop) sideways by 1.53 mm
  against the axis of the rear unit, which both channels share. Here all surfaces stand on one axis,
  which changes neither the focal length nor the place of the image.
- The table was read by an AI from the text of the patent and traced before it was taken.
