# Scanner lens, 7 elements, 46.18 mm, magnification -1.254

- lens: US6665131B2/example-4
- source: US6665131B2
- example: Example 4, table 5, in text.md
- type: scanner lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 46.18
- magnification: -1.254
- wavelength_um: 0.5461
- reading: AI

## Description

A scanner lens by Nikon Corporation from the patent "Imaging optical system". It has 7 elements with
spherical surfaces only. The focal length is 46.18 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line (587.6 nm).

## System

- Object at a distance of 60.8009 from surface 1.
- Stop: surface 7.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 15.8.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.79565 | 3.6 | 1.59527 / 67.87 | element 1 |
| 2 | -183.18135 | 1.3 | air |  |
| 3 | 17.10365 | 6.1 | 1.59527 / 67.87 | element 2 |
| 4 | -99.906 | 1.5 | 1.65803 / 39.69 | element 3 |
| 5 | 7.8014 | 2.8 | 1.65532 / 38.18 | element 4 |
| 6 | 12.11638 | 1.5 | air |  |
| 7 | infinity | 8.5 | air | stop |
| 8 | -9.56086 | 1.3 | 1.65803 / 39.69 | element 5 |
| 9 | 113.747 | 5.2 | 1.59527 / 67.87 | element 6 |
| 10 | -15.13224 | 0.1 | air |  |
| 11 | -603.51073 | 3.5 | 1.72056 / 47.92 | element 7 |
| 12 | -24.82567 | 73.12531 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 46.18 | mm | 0.18472 | printed | Example 4, table 5, in text.md |
| bf | paraxial image from the last surface |  | 73.12531 | mm | 0.27708 | printed | Example 4, table 5, in text.md |
| m | magnification |  | -1.254 |  | 0.006 | printed | example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table also prints the indexes at the s, C, d and g lines.
- The text gives the largest image height, 15.80 mm, and a largest numerical aperture of 0.09 in the
  description of the error curves. It does not say on which side the aperture is meant.
- The table was read by an AI from the text of the patent and traced before it was taken.
