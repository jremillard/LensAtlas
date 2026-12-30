# Zoom viewfinder, angular magnification 0.35 to 0.71

- lens: US5319405A/first-observing-system
- source: US5319405A
- example: First Observing System, in text.md
- type: viewfinder
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Canon Kabushiki Kaisha from the patent "Camera system": the eye looks through it
and sees the scene 0.35 to 0.71 times as large as without it. It is the finder that the camera uses at
short focal lengths. Its mirrors are left out, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 17.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 3 mm for drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d6 | d14 |
|---|---|---|---|---|
| 1 | 0.35 | 32.3 | 14.42 | 40.48 |
| 2 | 0.5 | not given | 9.04 | 44.29 |
| 3 | 0.71 | 17.6 | 5.23 | 49.67 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37 | 5 | 1.77250 / 49.6 | element 1 |
| 2 | -25.73 | 0.5 | air |  |
| 3 | 30 | 4 | 1.69680 / 55.5 | element 2 |
| 4 | -70 | 11 | air |  |
| 5 | 22 | 4 | 1.69680 / 55.5 | element 3 |
| 6 | -25 | d6 | air |  |
| 7 | 13 | 2.8 | 1.69680 / 55.5 | element 4 |
| 8 | -20 | 3 | air |  |
| 9 | -15 | 1.2 | 1.80518 / 25.4 | element 5 |
| 10 | 20 | 3 | air |  |
| 11 | 27 | 2.8 | 1.69680 / 55.5 | element 6 |
| 12 | -12.6 | 2 | air |  |
| 13 | 26 | 3 | 1.51633 / 64.1 | element 7 |
| 14 | -26 | d14 | air |  |
| 15 | 50 | 3 | 1.51633 / 64.1 | element 8 |
| 16 | -21.98 | 16 | air |  |
| 17 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.35 |  | 0.0055 | printed | lens table of the First Observing System in text.md |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.5 |  | 0.0055 | printed | lens table of the First Observing System in text.md |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 0.71 |  | 0.0055 | printed | lens table of the First Observing System in text.md |

## Printed but not compared

- All plots. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
- The last printed space, D16 = 16 mm, is taken as the distance to the pupil of the eye.
- The light leaves parallel at all three positions, within 0.03 dioptres. That checks the whole table.
