# Projection lens, 8 elements, 1 mm

- lens: US9753261B2/example-2
- source: US9753261B2
- example: Example 2, in text.md
- type: projection lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujifilm from the patent "Projection lens and projection-type display
apparatus". It has 8 elements with spherical surfaces only. The focal length is 1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 12.32 from surface 1.
- Stop: not given in the text. Use surface 10. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/2.5 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.438 | 0.21 | 1.902 / 25.1 |  |
| 2 | 13.638 | 0.1 | air |  |
| 3 | 1.566 | 0.18 | 1.5378 / 74.7 |  |
| 4 | 0.489 | 1.02 | air |  |
| 5 | -0.616 | 0.16 | 1.7618 / 26.5 |  |
| 6 | 2.496 | 0.01 | air |  |
| 7 | 4.208 | 0.19 | 1.816 / 46.6 |  |
| 8 | -0.943 | 0.02 | air |  |
| 9 | -2.951 | 0.15 | 1.618 / 63.3 |  |
| 10 | -1.037 | 0.02 | air |  |
| 11 | 15.519 | 0.16 | 1.7292 / 54.7 |  |
| 12 | -1.702 | 1.4 | air |  |
| 13 | -10.268 | 0.19 | 1.7292 / 54.7 |  |
| 14 | -2.538 | 0.02 | air |  |
| 15 | 51.34 | 0.2 | 1.9027 / 31.0 |  |
| 16 | -3.022 | 0.04 | air |  |
| 17 | infinity | 0.31 | 1.5163 / 64.1 | plane plate |
| 18 | infinity | 0.05 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.015 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: chosen by ray tracing. With the stop at this surface the picture is about as sharp off the
  axis as on it.
- The patent scales all lengths so that the focal length is 1.
- All lengths are printed with two or three decimals at a focal length of 1, so the focal length and
  the image distance fit only within about 1 %.
- The table was read by an AI from the text of the patent and traced before it was taken.
