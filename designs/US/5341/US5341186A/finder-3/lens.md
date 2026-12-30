# Zoom viewfinder, angular magnification 0.35 to 0.55

- lens: US5341186A/finder-3
- source: US5341186A
- example: Example 3 [Finder System], in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Olympus Optical Co., Ltd. from the patent "Active autofocusing type rangefinder
optical system": the eye looks through it and sees the scene 0.35 to 0.55 times as large as without
it. It is the finder of an autofocus camera; part of its lenses also serve the light of the
rangefinder.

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
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d4 |
|---|---|---|---|---|
| 1 | 0.35 | 25.2 | 1.315 | 9.035 |
| 2 | 0.44 | 19.5 | 3.316 | 7.76 |
| 3 | 0.55 | 15.4 | 4.876 | 6.199 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.985 | 2.925 | 1.49241 / 57.66 | element 1 |
| 2 | -50.324 | d2 | air | asphere |
| 3 | -9.721 | 1 | 1.58423 / 30.49 | element 2, asphere |
| 4 | 7.328 | d4 | air |  |
| 5 | 5.813 | 10.5 | 1.49241 / 57.66 | element 3, asphere |
| 6 | -7.078 | 8.268 | air | asphere |
| 7 | 14.144 | 30 | 1.49241 / 57.66 | element 4 |
| 8 | infinity | 0.7 | air |  |
| 9 | 15.09 | 4 | 1.49241 / 57.66 | element 5, asphere |
| 10 | -34.368 | 15 | air |  |
| 11 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | 8.8004e-05 | -1.1053e-06 | 1.0553e-08 |
| 3 | 0 | 0.0012665 | -4.5753e-05 | 1.0995e-06 |
| 5 | 0 | -0.0010343 | 3.2423e-05 | -1.4015e-06 |
| 6 | 0 | 0.0011272 | -3.7745e-06 | 1.4733e-06 |
| 9 | 0 | -0.00013389 | 5.2248e-06 | -1.2695e-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.35 |  | 0.0055 | printed | lens table of Example 3 [Finder System] in text.md |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.44 |  | 0.0055 | printed | lens table of Example 3 [Finder System] in text.md |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 0.55 |  | 0.0055 | printed | lens table of Example 3 [Finder System] in text.md |

## Printed but not compared

- All plots. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
- The printed conical coefficient P is 1 + K.
