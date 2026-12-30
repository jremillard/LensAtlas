# Stereo endoscope objective, 12 elements, focus from 28 to 57 mm

- lens: US11187886B2/example-1
- source: US11187886B2
- example: Example 1, table 1 in text.md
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

| position | object distance | d21 | d23 |
|---|---|---|---|
| 1 | 57 | 0.48 | 0.98 |
| 2 | 28 | 0.29 | 1.17 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.25 | 1.76823 / 72.24 | cover glass |
| 2 | infinity | 0.25 | air |  |
| 3 | infinity | 0.4 | 1.88300 / 40.77 |  |
| 4 | 1.197 | 0.68 | air | asphere |
| 5 | 2.901 | 0.89 | 1.80809 / 22.76 |  |
| 6 | -1.323 | 0.24 | 1.88300 / 40.77 |  |
| 7 | -4.585 | 0.25 | air |  |
| 8 | -8.168 | 0.16 | 1.92286 / 18.90 |  |
| 9 | 2.954 | 0.73 | 1.43875 / 94.66 |  |
| 10 | -1.562 | 0.32 | air |  |
| 11 | infinity | 0.32 | air | stop |
| 12 | 3.661 | 0.81 | 1.43875 / 94.66 | asphere |
| 13 | -30.817 | 0.04 | air |  |
| 14 | 4.321 | 1.06 | 1.88300 / 40.77 |  |
| 15 | -11.682 | 0.32 | 1.85025 / 30.05 |  |
| 16 | 6.472 | 0.4 | air |  |
| 17 | -19.46 | 0.24 | 1.80610 / 40.93 |  |
| 18 | 2.904 | 0.4 | air | asphere |
| 19 | 10.693 | 0.2 | 1.66680 / 33.05 |  |
| 20 | 3.461 | 1.22 | 1.75500 / 52.33 |  |
| 21 | -8.186 | d21 | air |  |
| 22 | 14.823 | 1.3 | 1.88300 / 40.77 | asphere |
| 23 | -8.888 | d23 | air | asphere |
| 24 | infinity | 0.4 | 1.51633 / 64.14 | filter or cover glass |
| 25 | infinity | 0.3 | 1.50697 / 63.26 | filter or cover glass |
| 26 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 4 | -0.293 | 3.44195E-03 | -8.86999E-04 |
| 12 | 0 | -5.33003E-04 | -9.17795E-05 |
| 18 | 0 | 3.136E-03 | -3.57186E-04 |
| 22 | 0 | -2.24341E-03 | -1.24521E-04 |
| 23 | 0 | -1.60118E-04 | -2.10235E-04 |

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
  patent moves the axis of the front unit (the lenses in front of the stop) sideways by 0.98 mm
  against the axis of the rear unit, which both channels share. Here all surfaces stand on one axis,
  which changes neither the focal length nor the place of the image.
- The table was read by an AI from the text of the patent and traced before it was taken.
