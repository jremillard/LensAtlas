# Stereo endoscope objective, 12 elements, focus from 29 to 64 mm

- lens: US11187886B2/example-11
- source: US11187886B2
- example: Example 11, table 11 in text.md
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
- Stop: surface 11.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | object distance | d11 | d13 |
|---|---|---|---|
| 1 | 64 | 0.19 | 0.88 |
| 2 | 29 | 0.98 | 0.09 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.27 | 1.76823 / 72.24 | cover glass |
| 2 | infinity | 0.27 | air |  |
| 3 | infinity | 0.46 | 1.88300 / 40.77 |  |
| 4 | 1.531 | 0.54 | air | asphere |
| 5 | 2.536 | 1.62 | 1.80809 / 22.76 |  |
| 6 | -1.414 | 0.27 | 1.89190 / 37.13 |  |
| 7 | -9.585 | 0.15 | air |  |
| 8 | -4.983 | 0.23 | 1.92286 / 18.90 |  |
| 9 | 5.772 | 0.81 | 1.43875 / 94.66 | asphere |
| 10 | -2.116 | 0.05 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | -25.897 | 0.46 | 1.43875 / 94.66 |  |
| 13 | -4.86 | d13 | air | asphere |
| 14 | 4.058 | 1.28 | 1.43875 / 94.66 | asphere |
| 15 | -45.636 | 0.05 | air |  |
| 16 | 5.783 | 0.97 | 1.88300 / 40.77 |  |
| 17 | -28.155 | 0.37 | 1.84666 / 23.78 |  |
| 18 | 6.846 | 0.82 | air |  |
| 19 | -8.926 | 0.32 | 1.64250 / 58.37 |  |
| 20 | 3.855 | 0.59 | air |  |
| 21 | 9.614 | 0.91 | 1.43875 / 94.66 |  |
| 22 | -5.528 | 0.05 | air |  |
| 23 | 4.704 | 0.91 | 1.88300 / 40.77 |  |
| 24 | 20.245 | 1.85 | air |  |
| 25 | infinity | 0.4 | 1.51633 / 64.14 | filter or cover glass |
| 26 | infinity | 0.35 | 1.50697 / 63.26 | filter or cover glass |
| 27 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 4 | -0.489 | 4.63651E-03 | 0 |
| 9 | 0 | -2.87503E-03 | 0 |
| 13 | 0 | -6.76425E-05 | 0 |
| 14 | 0 | -9.30817E-04 | -2.57386E-05 |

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
  patent moves the axis of the front unit (the lenses in front of the stop and the meniscus behind
  it) sideways by 1.1 mm against the axis of the rear unit, which both channels share. Here all
  surfaces stand on one axis, which changes neither the focal length nor the place of the image.
- The table was read by an AI from the text of the patent and traced before it was taken.
