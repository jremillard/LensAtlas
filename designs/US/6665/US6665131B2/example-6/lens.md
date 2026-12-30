# Scanner lens, 7 elements, 46.584 mm, magnification -1.254

- lens: US6665131B2/example-6
- source: US6665131B2
- example: Example 6, table 7, in text.md
- type: scanner lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 46.584
- magnification: -1.254
- wavelength_um: 0.5461
- reading: AI

## Description

A scanner lens by Nikon Corporation from the patent "Imaging optical system". It has 7 elements with
spherical surfaces only. The focal length is 46.584 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line (587.6 nm).

## System

- Object at a distance of 60.80327 from surface 1.
- Stop: surface 7.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.82309 | 3.6 | 1.59527 / 67.87 | element 1 |
| 2 | -182.77199 | 1.2 | air |  |
| 3 | 17.10931 | 6.3 | 1.5899 / 68.27 | element 2 |
| 4 | -99.91051 | 1.5 | 1.65803 / 39.63 | element 3 |
| 5 | 7.8 | 2.9 | 1.65532 / 38.18 | element 4 |
| 6 | 12.11317 | 1.5 | air |  |
| 7 | infinity | 8.5 | air | stop |
| 8 | -9.57508 | 1.3 | 1.65803 / 39.63 | element 5 |
| 9 | 113.82233 | 5.2 | 1.5899 / 68.27 | element 6 |
| 10 | -15.14809 | 0.1 | air |  |
| 11 | -601.07281 | 3.5 | 1.72056 / 47.92 | element 7 |
| 12 | -24.82086 | 75.16351 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 46.584 | mm | 0.186336 | printed | Example 6, table 7, in text.md |
| bf | paraxial image from the last surface |  | 75.16351 | mm | 0.279504 | printed | Example 6, table 7, in text.md |
| m | magnification |  | -1.254 |  | 0.006 | printed | example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table also prints the indexes at the s, C, d and g lines.
- **Doubtful values:** the printed magnification -1.254. The printed distances of object and image
  give -1.295, and the focal length and the image distance agree to four digits. Examples 4 and 5
  print the same number, and there it fits.
- The table was read by an AI from the text of the patent and traced before it was taken.
