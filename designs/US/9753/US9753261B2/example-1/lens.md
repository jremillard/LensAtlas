# Projection lens, 8 elements, 1 mm

- lens: US9753261B2/example-1
- source: US9753261B2
- example: Example 1, in text.md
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

- Object at a distance of 12.42 from surface 1.
- Stop: not given in the text. Use surface 8. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/2.5 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.295 | 0.2 | 1.8467 / 23.8 |  |
| 2 | 12.291 | 0.08 | air |  |
| 3 | 1.384 | 0.19 | 1.6204 / 60.3 |  |
| 4 | 0.492 | 0.99 | air |  |
| 5 | -0.622 | 0.16 | 1.7408 / 27.8 |  |
| 6 | 3.544 | 0.01 | air |  |
| 7 | infinity | 0.18 | 1.7725 / 49.6 |  |
| 8 | -0.946 | 0.02 | air |  |
| 9 | -4.388 | 0.16 | 1.497 / 81.5 |  |
| 10 | -1.058 | 0.02 | air |  |
| 11 | 20.144 | 0.17 | 1.7292 / 54.7 |  |
| 12 | -1.363 | 1.52 | air |  |
| 13 | -20.682 | 0.18 | 1.7292 / 54.7 |  |
| 14 | -2.959 | 0.02 | air |  |
| 15 | 10.344 | 0.18 | 1.7725 / 49.6 |  |
| 16 | -3.829 | 0.05 | air |  |
| 17 | infinity | 0.31 | 1.5163 / 64.1 | plane plate |
| 18 | infinity | 0.05 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.015 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: chosen by ray tracing. With the stop at this surface the picture is about as sharp off the
  axis as on it.
- The patent scales all lengths so that the focal length is 1.
- All lengths are printed with two or three decimals at a focal length of 1, so the focal length and
  the image distance fit only within about 1 %.
- The table was read by an AI from the text of the patent and traced before it was taken.
