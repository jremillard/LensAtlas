# Stereo endoscope objective, 12 elements, focus from 30 to 65 mm

- lens: US11187886B2/example-12
- source: US11187886B2
- example: Example 12, table 12 in text.md
- type: endoscope objective
- elements: 12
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
- Stop: surface 13.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | object distance | d10 | d12 |
|---|---|---|---|
| 1 | 65 | 0.43 | 0.93 |
| 2 | 30 | 1.17 | 0.19 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.28 | 1.76823 / 72.24 | cover glass |
| 2 | infinity | 0.28 | air |  |
| 3 | infinity | 0.46 | 1.88300 / 40.77 |  |
| 4 | 1.559 | 0.54 | air | asphere |
| 5 | 2.685 | 1.43 | 1.80809 / 22.76 |  |
| 6 | -1.494 | 0.28 | 1.89190 / 37.13 |  |
| 7 | -9.919 | 0.18 | air |  |
| 8 | -5.149 | 0.23 | 1.92286 / 18.90 |  |
| 9 | 5.638 | 0.86 | 1.43875 / 94.66 | asphere |
| 10 | -2.113 | d10 | air |  |
| 11 | -25.487 | 0.46 | 1.43875 / 94.66 |  |
| 12 | -4.921 | d12 | air | asphere |
| 13 | infinity | 0 | air | stop |
| 14 | 3.873 | 0.84 | 1.43875 / 94.66 | asphere |
| 15 | -109.496 | 0.05 | air |  |
| 16 | 5.701 | 1.05 | 1.88300 / 40.77 |  |
| 17 | -19.988 | 0.37 | 1.84666 / 23.78 |  |
| 18 | 7.039 | 0.84 | air |  |
| 19 | -12.304 | 0.32 | 1.64250 / 58.37 |  |
| 20 | 3.36 | 0.51 | air |  |
| 21 | 10.841 | 0.93 | 1.43875 / 94.66 |  |
| 22 | -5.498 | 0.05 | air |  |
| 23 | 5.045 | 0.93 | 1.88300 / 40.77 |  |
| 24 | 19.422 | 1.94 | air |  |
| 25 | infinity | 0.4 | 1.51633 / 64.14 | filter or cover glass |
| 26 | infinity | 0.35 | 1.50697 / 63.26 | filter or cover glass |
| 27 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 4 | -0.522 | 8.9221E-03 | 0 |
| 9 | 0 | -5.74838E-03 | 0 |
| 12 | 0 | -2.08644E-04 | 0 |
| 14 | 0 | -1.1001E-03 | -3.46516E-05 |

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

- The table prints no index for the plate behind surface 25. All other examples have a plate of
  1.51633 / 64.14 there, 0.40 thick in most. With it the image falls on the printed plane within
  0.011 mm, without it 0.146 mm in front of it.
- The table is for one of the two channels, left and right, that give the depth in the picture. The
  patent moves the axis of the front unit (the lenses in front of the stop) sideways by 1.11 mm
  against the axis of the rear unit, which both channels share. Here all surfaces stand on one axis,
  which changes neither the focal length nor the place of the image.
- The table was read by an AI from the text of the patent and traced before it was taken.
