# Stereo endoscope objective, 12 elements, focus from 25 to 55 mm

- lens: US11187886B2/example-9
- source: US11187886B2
- example: Example 9, table 9 in text.md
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

| position | object distance | d10 | d12 | d22 | d24 |
|---|---|---|---|---|---|
| 1 | 55 | 0.43 | 0.48 | 0.23 | 1.54 |
| 2 | 25 | 0.83 | 0.08 | 0.15 | 1.62 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.25 | 1.76823 / 72.24 | cover glass |
| 2 | infinity | 0.2 | air |  |
| 3 | infinity | 0.38 | 1.88300 / 40.77 |  |
| 4 | 1.232 | 0.45 | air | asphere |
| 5 | 2.126 | 1.37 | 1.80809 / 22.76 |  |
| 6 | -1.283 | 0.23 | 1.89190 / 37.13 |  |
| 7 | -8.122 | 0.09 | air |  |
| 8 | -4.18 | 0.19 | 1.92286 / 18.90 |  |
| 9 | 4.581 | 0.73 | 1.43875 / 94.66 |  |
| 10 | -1.725 | d10 | air |  |
| 11 | -16.894 | 0.38 | 1.43875 / 94.66 |  |
| 12 | -3.994 | d12 | air | asphere |
| 13 | infinity | 0 | air | stop |
| 14 | 3.138 | 0.76 | 1.43875 / 94.66 | asphere |
| 15 | -27.271 | 0.04 | air |  |
| 16 | 4.663 | 0.76 | 1.88300 / 40.77 |  |
| 17 | -45.015 | 0.3 | 1.84666 / 23.78 |  |
| 18 | 5.644 | 0.68 | air |  |
| 19 | -11.783 | 0.27 | 1.64250 / 58.37 |  |
| 20 | 2.635 | 0.42 | air |  |
| 21 | 7.906 | 0.76 | 1.43875 / 94.66 |  |
| 22 | -5.249 | d22 | air |  |
| 23 | 5.327 | 0.76 | 1.88300 / 40.77 |  |
| 24 | 59.414 | d24 | air | asphere |
| 25 | infinity | 0.3 | 1.51633 / 64.14 | filter or cover glass |
| 26 | infinity | 0.3 | 1.50697 / 63.26 | filter or cover glass |
| 27 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 4 | -0.56 | 1.4591E-02 | 0 |
| 12 | 0 | -1.6817E-03 | 0 |
| 14 | 0 | -2.31984E-03 | -1.46364E-04 |
| 24 | 0 | -2.33049E-04 | 0 |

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
  patent moves the axis of the front unit (the lenses in front of the stop) sideways by 1.1 mm
  against the axis of the rear unit, which both channels share. Here all surfaces stand on one axis,
  which changes neither the focal length nor the place of the image.
- The table was read by an AI from the text of the patent and traced before it was taken.
