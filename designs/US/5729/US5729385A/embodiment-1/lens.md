# Relay lens, 8 elements

- lens: US5729385A/embodiment-1
- source: US5729385A
- example: Embodiment 1
- type: microscope relay lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 1.6
- wavelength_um: 0.5876
- reading: AI

## Description

A relay lens by Olympus Optical Co., Ltd. from the patent "Microscope optical system". It has 8
elements with spherical surfaces only. Object and image are both at finite distances.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The surfaces are in the order of the patent.

## System

- Object at a distance of 197 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 9.85 mm for
  drawings.
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68.754 | 7.73 | 1.48749 / 70.21 | element 1 |
| 2 | -37.568 | 3.44 | 1.8061 / 40.95 | element 2 |
| 3 | -102.848 | 0.697 | air |  |
| 4 | 84.31 | 6.02 | 1.834 / 37.17 | element 3 |
| 5 | -50.71 | 3.03 | 1.6445 / 40.85 | element 4 |
| 6 | 40.662 | 426.734 | air |  |
| 7 | -104.154 | 4.2 | 1.6134 / 43.84 | element 5 |
| 8 | 199.976 | 4 | 1.834 / 37.17 | element 6 |
| 9 | -202.513 | 0.5 | air |  |
| 10 | 157.532 | 4 | 1.8061 / 40.95 | element 7 |
| 11 | 82.098 | 9.78 | 1.43875 / 94.97 | element 8 |
| 12 | -134.412 | 279.605 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification, absolute value, object at the given distance |  | 1.6 |  | 0.016 | printed | text next to the table |
| image | distance from the last surface of the table to the paraxial image |  | 279.605 | mm | 1.12 | printed | last distance of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent office, because the program could not read
  it. The printed values were calculated from it with a separate paraxial program. A second AI then
  compared this file with the patent.
