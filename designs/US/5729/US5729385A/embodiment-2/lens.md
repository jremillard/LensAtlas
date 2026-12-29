# Relay lens, 5 elements

- lens: US5729385A/embodiment-2
- source: US5729385A
- example: Embodiment 2
- type: microscope relay lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A relay lens by Olympus Optical Co., Ltd. from the patent "Microscope optical system". It has 5
elements with spherical surfaces only. It is afocal: parallel light enters and parallel light
leaves.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The surfaces are in the order of the patent.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 1 mm for drawings.
- Field: not given.
- Image plane: none, the light leaves parallel. The last thickness is chosen freely.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.314 | 3.52 | 1.48749 / 70.21 | element 1 |
| 2 | -367.18 | 1.2 | air |  |
| 3 | 163.098 | 3.7 | 1.48749 / 70.21 | element 2 |
| 4 | -49.09 | 3.15 | 1.69895 / 30.12 | element 3 |
| 5 | -197.059 | 16.13 | air |  |
| 6 | -95.011 | 2.5 | 1.84666 / 23.78 | element 4 |
| 7 | -34.138 | 1.8 | 1.72916 / 54.68 | element 5 |
| 8 | 39.369 | 10 | air | to a free distance |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification of the image: diameter of the leaving beam divided by that of the entering beam |  | 0.625 |  | 0.0025 | printed | text next to the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent office, because the program could not read
  it. The printed values were calculated from it with a separate paraxial program. A second AI then
  compared this file with the patent.
- Field: the plots of the patent show image heights of 11 and 4.5, but for the whole microscope of
  the third embodiment, not for this lens group.
