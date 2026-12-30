# Stereo endoscope objective, 11 elements, focus from 3.3 to 34 mm

- lens: US11058287B2/example-4
- source: US11058287B2
- example: Example 4, table 4 in text.md
- type: endoscope objective
- elements: 11
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 2
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

An objective for the tip of a stereo endoscope by Olympus, one of a pair of equal ones. Moving
lenses change the focus, and with it the angle between the two views.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 12.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | object distance | d2 | d4 | d14 | d16 |
|---|---|---|---|---|---|
| 1 | 3.3 | 2.45 | 0.98 | 0.84 | 0.43 |
| 2 | 34 | 0.25 | 3.18 | 0.28 | 0.99 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4 | 1.88300 / 40.77 | cover glass |
| 2 | infinity | d2 | air |  |
| 3 | infinity | 0.67 | 1.88300 / 40.77 |  |
| 4 | 1.781 | d4 | air | asphere |
| 5 | -4.778 | 0.47 | 1.88300 / 40.77 |  |
| 6 | 2.026 | 1.32 | 1.60311 / 60.64 |  |
| 7 | -2.616 | 0.08 | air |  |
| 8 | -3.919 | 1 | 1.48749 / 70.24 |  |
| 9 | -3.105 | 0.08 | air |  |
| 10 | 41.122 | 1.09 | 1.74320 / 49.30 |  |
| 11 | -6.197 | 0.08 | air |  |
| 12 | infinity | 0.08 | air | stop |
| 13 | 3.648 | 0.88 | 1.74320 / 49.30 |  |
| 14 | -22.644 | d14 | air |  |
| 15 | 7.023 | 0.5 | 1.88300 / 40.77 | asphere |
| 16 | 1.527 | d16 | air | asphere |
| 17 | 6.782 | 1.17 | 1.88300 / 40.77 |  |
| 18 | -2.456 | 0.17 | air |  |
| 19 | -3.688 | 0.48 | 1.92286 / 18.90 |  |
| 20 | 2.696 | 1.03 | 1.74320 / 49.30 |  |
| 21 | -4.345 | 0.13 | air |  |
| 22 | -6.172 | 0.87 | 1.88300 / 40.77 | asphere |
| 23 | -5.281 | 0.19 | air | asphere |
| 24 | infinity | 1.3 | 1.51009 / 63.64 | filter or cover glass |
| 25 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 4 | 0.404 | 0 |
| 15 | 0 | -1.34664E-02 |
| 16 | 0 | -1.29253E-02 |
| 22 | 0 | 4.8101E-03 |
| 23 | 0 | 5.04437E-03 |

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

- The space between the stop (surface 12) and surface 13 is headed "Variable", but no value is
  printed. Example 6, which has nearly the same lenses, prints 0.08. With 0.08 the image falls on
  the printed plane at both distances within 0.006 mm, so 0.08 is used.
- The table is for one of the two channels, left and right, that give the depth in the picture.
- The table was read by an AI from the text of the patent and traced before it was taken.
