# Viewfinder, angular magnification 0.4

- lens: US5341186A/finder-1
- source: US5341186A
- example: Example 1 [Finder System], in text.md
- type: viewfinder
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Olympus Optical Co., Ltd. from the patent "Active autofocusing type rangefinder
optical system": the eye looks through it and sees the scene 0.4 times as large as without it. It is
the finder of an autofocus camera; part of its lenses also serve the light of the rangefinder.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 3 mm for
  drawings.
- Half field: 24 degrees.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.183 | 1.9 | 1.49241 / 57.66 | element 1, asphere |
| 2 | -100 | 0.2 | air |  |
| 3 | infinity | 9 | 1.49241 / 57.66 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 100 | 3.49 | 1.49241 / 57.66 | element 2 |
| 6 | -3.958 | 4.82 | air | asphere |
| 7 | 21.5 | 30 | 1.49241 / 57.66 | element 3 |
| 8 | infinity | 0.78 | air |  |
| 9 | 16.093 | 2.48 | 1.49241 / 57.66 | element 4, asphere |
| 10 | -31.759 | 15 | air |  |
| 11 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -1.532 | -0.00019713 | -2.1883e-06 | -7.8732e-08 |
| 6 | -0.7572 | 0.0014551 | -3.0682e-05 | 1.0655e-06 |
| 9 | 0 | -0.00019777 | 6.2186e-06 | -9.4839e-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification, absolute value | small angles, seen from the pupil of the eye | 0.4 |  | 0.0055 | printed | lens table of Example 1 [Finder System] in text.md |

## Printed but not compared

- All plots. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
- The printed conical coefficient P is 1 + K.
