# Scanner lens, 7 elements, 46.365 mm, magnification -1.254

- lens: US6665131B2/example-5
- source: US6665131B2
- example: Example 5, table 6, in text.md
- type: scanner lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 46.365
- magnification: -1.254
- wavelength_um: 0.5461
- reading: AI

## Description

A scanner lens by Nikon Corporation from the patent "Imaging optical system". It has 7 elements with
spherical surfaces only. The focal length is 46.365 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line (587.6 nm).

## System

- Object at a distance of 60.49928 from surface 1.
- Stop: surface 7.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.82211 | 3.3 | 1.59527 / 67.87 | element 1 |
| 2 | -158.35126 | 1.9 | air |  |
| 3 | 16.73286 | 6.1 | 1.59527 / 67.87 | element 2 |
| 4 | -89.93069 | 1.5 | 1.65803 / 39.69 | element 3 |
| 5 | 7.761 | 2.8 | 1.65532 / 38.18 | element 4 |
| 6 | 11.97939 | 1.5 | air |  |
| 7 | infinity | 8.5 | air | stop |
| 8 | -9.62378 | 1.3 | 1.65803 / 39.69 | element 5 |
| 9 | 113.72428 | 5.2 | 1.59527 / 67.87 | element 6 |
| 10 | -15.2235 | 0.1 | air |  |
| 11 | -645.19078 | 3.4 | 1.72056 / 47.92 | element 7 |
| 12 | -24.60538 | 73.41677 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 46.365 | mm | 0.18546 | printed | Example 5, table 6, in text.md |
| bf | paraxial image from the last surface |  | 73.41677 | mm | 0.27819 | printed | Example 5, table 6, in text.md |
| m | magnification |  | -1.254 |  | 0.006 | printed | example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table also prints the indexes at the s, C, d and g lines.
- The table was read by an AI from the text of the patent and traced before it was taken.
