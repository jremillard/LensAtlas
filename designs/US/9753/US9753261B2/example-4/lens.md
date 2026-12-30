# Projection lens, 8 elements, 1 mm

- lens: US9753261B2/example-4
- source: US9753261B2
- example: Example 4, in text.md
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

- Object at a distance of 9.65 from surface 1.
- Stop: not given in the text. Use surface 8. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/2.5 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.987 | 0.26 | 1.8 / 29.8 |  |
| 2 | 18.606 | 0.05 | air |  |
| 3 | 1.353 | 0.17 | 1.4875 / 70.2 |  |
| 4 | 0.46 | 0.83 | air |  |
| 5 | -0.377 | 0.08 | 1.699 / 30.1 |  |
| 6 | 13.421 | 0.01 | air |  |
| 7 | -3.419 | 0.16 | 1.6204 / 60.3 |  |
| 8 | -0.551 | 0.01 | air |  |
| 9 | -2.574 | 0.15 | 1.6204 / 60.3 |  |
| 10 | -0.642 | 0.01 | air |  |
| 11 | 4.214 | 0.14 | 1.6204 / 60.3 |  |
| 12 | -2.439 | 1.2 | air |  |
| 13 | -8.041 | 0.18 | 1.713 / 53.9 |  |
| 14 | -1.908 | 0.01 | air |  |
| 15 | -48.247 | 0.19 | 1.713 / 53.9 |  |
| 16 | -2.051 | 0.04 | air |  |
| 17 | infinity | 0.29 | 1.5163 / 64.0 | plane plate |
| 18 | infinity | 0.05 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.015 | printed | Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: chosen by ray tracing. With the stop at this surface the picture is about as sharp off the
  axis as on it.
- The patent scales all lengths so that the focal length is 1.
- All lengths are printed with two or three decimals at a focal length of 1, so the focal length and
  the image distance fit only within about 1 %.
- The table was read by an AI from the text of the patent and traced before it was taken.
