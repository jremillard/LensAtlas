# Scanner lens, 14 elements, 99.804 mm, magnification -0.8664

- lens: US6665131B2/example-1
- source: US6665131B2
- example: Example 1, table 1, in text.md
- type: scanner lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 99.804
- magnification: -0.8664
- wavelength_um: 0.5461
- reading: AI

## Description

A scanner lens by Nikon Corporation from the patent "Imaging optical system". It has 14 elements
with spherical surfaces only. The focal length is 99.804 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line (587.6 nm).

## System

- Object at a distance of 155.075 from surface 1.
- Stop: surface 11.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.611 | 5.4 | 1.49926 / 82.52 | element 1 |
| 2 | -349.981 | 1.9 | 1.518723 / 64.1 | element 2 |
| 3 | 147.015 | 0.2 | air |  |
| 4 | 64.455 | 1.9 | 1.529262 / 51.35 | element 3 |
| 5 | 27.256 | 6 | 1.595274 / 67.87 | element 4 |
| 6 | 104.65 | 0.3 | air |  |
| 7 | 36.883 | 5.2 | 1.595274 / 67.87 | element 5 |
| 8 | 143.239 | 1.9 | 1.516786 / 54.55 | element 6 |
| 9 | 16.6502 | 5.2 | 1.615215 / 58.54 | element 7 |
| 10 | 20.7999 | 12.2 | air |  |
| 11 | infinity | 11.7 | air | stop |
| 12 | -19.3005 | 5.1 | 1.529262 / 51.35 | element 8 |
| 13 | -17.0002 | 2 | 1.516786 / 54.55 | element 9 |
| 14 | -98.205 | 5.1 | 1.595274 / 67.87 | element 10 |
| 15 | -33.123 | 0.3 | air |  |
| 16 | -121.029 | 7.1 | 1.595274 / 67.87 | element 11 |
| 17 | -26.53 | 1.9 | 1.529262 / 51.35 | element 12 |
| 18 | -77.998 | 0.3 | air |  |
| 19 | -399.919 | 1.9 | 1.518723 / 64.1 | element 13 |
| 20 | 89.173 | 7.2 | 1.49926 / 82.52 | element 14 |
| 21 | -59.701 | 100 | air |  |
| 22 | infinity | 0.8 | 1.520327 / 58.9 | shield glass |
| 23 | infinity | 26.85928 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 99.804 | mm | 0.399216 | printed | Example 1, table 1, in text.md |
| bf | paraxial image from the last surface |  | 26.85928 | mm | 0.598824 | printed | Example 1, table 1, in text.md |
| m | magnification |  | -0.8664 |  | 0.004 | printed | example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table also prints the indexes at the g, C, F and s lines.
- The table was read by an AI from the text of the patent and traced before it was taken.
