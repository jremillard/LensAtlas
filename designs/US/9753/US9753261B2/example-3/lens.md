# Projection lens, 8 elements, 1 mm

- lens: US9753261B2/example-3
- source: US9753261B2
- example: Example 3, in text.md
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

- Object at a distance of 16.19 from surface 1.
- Stop: not given in the text. Use surface 6. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/2.5 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.999 | 0.25 | 1.902 / 25.1 |  |
| 2 | 67.474 | 0.38 | air |  |
| 3 | 1.963 | 0.19 | 1.497 / 81.5 |  |
| 4 | 0.514 | 1.24 | air |  |
| 5 | -0.679 | 0.09 | 1.902 / 25.1 |  |
| 6 | 2.278 | 0.26 | 1.816 / 46.6 |  |
| 7 | -0.781 | 0.02 | air |  |
| 8 | -4.968 | 0.13 | 1.882 / 37.2 |  |
| 9 | -1.575 | 0.02 | air |  |
| 10 | 3.74 | 0.15 | 1.8348 / 42.7 |  |
| 11 | -7.891 | 1.42 | air |  |
| 12 | -7.194 | 0.2 | 1.7292 / 54.7 |  |
| 13 | -2.348 | 0.02 | air |  |
| 14 | -21.581 | 0.21 | 1.882 / 37.2 |  |
| 15 | -2.583 | 0.02 | air |  |
| 16 | infinity | 0.32 | 1.5163 / 64.1 | plane plate |
| 17 | infinity | 0.05 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.015 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: chosen by ray tracing. With the stop at this surface the picture is about as sharp off the
  axis as on it.
- The patent scales all lengths so that the focal length is 1.
- All lengths are printed with two or three decimals at a focal length of 1, so the focal length and
  the image distance fit only within about 1 %.
- The table was read by an AI from the text of the patent and traced before it was taken.
