# Camera lens, 8 elements, 100.01 mm, f/2.8

- lens: US5790324A/embodiment-1
- source: US5790324A
- example: Table 1, Embodiment 1 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100.01
- f_number: 2.8
- half_field_deg: 41
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Samsung Aerospace Industries, Ltd. from the patent "Wide-angle photographic lens
system". It has 8 elements with spherical surfaces only. The focal length is 100.01 mm at f/2.8,
with a half field of 41 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 228.41 | 14.17 | 1.67003 / 47.2 | element 1 |
| 2 | 716.89 | 3.83 | air |  |
| 3 | 130.24 | 10.79 | 1.6228 / 56.91 | element 2 |
| 4 | 41.64 | 20.5 | air |  |
| 5 | 662.32 | 6.79 | 1.63854 / 55.45 | element 3 |
| 6 | 69.67 | 8.54 | air |  |
| 7 | 103.13 | 39.62 | 1.7552 / 27.53 | element 4 |
| 8 | -1377.49 | 7.5 | air |  |
| 9 | 150.6 | 17.17 | 1.6968 / 55.46 | element 5 |
| 10 | -98.25 | 33.25 | 1.80518 / 25.46 | element 6 |
| 11 | 159.26 | 6.37 | air |  |
| 12 | -319.04 | 9.12 | 1.72 / 50.34 | element 7 |
| 13 | -75.6 | 0.42 | air |  |
| 14 | -30915.97 | 7.79 | 1.6779 / 55.52 | element 8 |
| 15 | -150.29 | 156.76 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100.01 | mm | 0.4 | printed | Table 1, Embodiment 1 in text.md |
| bf | paraxial focus from the last surface |  | 156.76 | mm | 0.60006 | printed | Table 1, Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length of the first four lenses is -156.97, as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
