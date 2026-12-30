# Scanner lens, 13 elements, 97.015 mm, magnification -0.8664

- lens: US6665131B2/example-2
- source: US6665131B2
- example: Example 2, table 2, in text.md
- type: scanner lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 97.015
- magnification: -0.8664
- wavelength_um: 0.5461
- reading: AI

## Description

A scanner lens by Nikon Corporation from the patent "Imaging optical system". It has 13 elements
with spherical surfaces only. The focal length is 97.015 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line (587.6 nm).

## System

- Object at a distance of 161.8772 from surface 1.
- Stop: surface 11.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 114.35514 | 6.8 | 1.49926 / 82.52 | element 1 |
| 2 | -56.53694 | 1.9 | 1.518723 / 64.1 | element 2 |
| 3 | 378.20327 | 0.1 | air |  |
| 4 | 51.04294 | 1.9 | 1.529262 / 51.35 | element 3 |
| 5 | 25.33426 | 7.4 | 1.595274 / 67.87 | element 4 |
| 6 | 139.39757 | 0.1 | air |  |
| 7 | 37.22778 | 5.8 | 1.595274 / 67.87 | element 5 |
| 8 | 310.91251 | 1.9 | 1.516786 / 54.55 | element 6 |
| 9 | 17.6805 | 5.1 | 1.615215 / 58.54 | element 7 |
| 10 | 21.11253 | 12 | air |  |
| 11 | infinity | 11 | air | stop |
| 12 | -20.1724 | 7.1 | 1.529262 / 51.35 | element 8 |
| 13 | -129.29627 | 6.1 | 1.595274 / 67.87 | element 9 |
| 14 | -35.61189 | 0.1 | air |  |
| 15 | -180.6142 | 6.4 | 1.595274 / 67.87 | element 10 |
| 16 | -31.31239 | 1.9 | 1.529262 / 51.35 | element 11 |
| 17 | -49.98169 | 0.1 | air |  |
| 18 | -238.02781 | 1.9 | 1.518723 / 64.1 | element 12 |
| 19 | 101.5661 | 5.1 | 1.49926 / 82.52 | element 13 |
| 20 | -137.43913 | 50 | air |  |
| 21 | infinity | 0.8 | 1.520327 / 58.9 | shield glass |
| 22 | infinity | 69.6238 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 97.015 | mm | 0.38806 | printed | Example 2, table 2, in text.md |
| bf | paraxial image from the last surface |  | 69.6238 | mm | 0.58209 | printed | Example 2, table 2, in text.md |
| m | magnification |  | -0.8664 |  | 0.004 | printed | example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table also prints the indexes at the g, C, F and s lines.
- The table was read by an AI from the text of the patent and traced before it was taken.
