# Projection lens, 5 elements, 9.979 mm

- lens: US8363327B2/example-4
- source: US8363327B2
- example: Example 4, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.979
- half_field_deg: 21
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Young Optics from the patent "Projection lens". It has 5 elements with 4
aspheric surfaces. The focal length is 9.979 mm, with a half field of 21 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number: not given in the text. No expected value depends on it. Use F/2.5 for drawings.
- Half field: 21 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.65806 | 2.622283 | 1.525279 / 55.95076 | asphere |
| 2 | -5.08597 | 0.1 | air | asphere |
| 3 | infinity | 0.1 | air | stop |
| 4 | 10.95166 | 1.705105 | 1.697426 / 56.83646 |  |
| 5 | -16.0621 | 0.1 | air |  |
| 6 | 4.002811 | 1.594382 | 1.525279 / 55.95076 | asphere |
| 7 | 9.583605 | 0.223399 | air | asphere |
| 8 | 15.72755 | 1.006873 | 1.845613 / 24.188 |  |
| 9 | 4.192296 | 7.301892 | air |  |
| 10 | 7.563638 | 3.156196 | 1.563285 / 42.24884 |  |
| 11 | 99.50797 | 0.380879 | air |  |
| 12 | infinity | 0.4 | 1.506903 / 63.1029 | plane plate |
| 13 | infinity | 0.306 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -1.74354 | 4.497E-04 | 5.9283E-05 | -1.0369E-05 | 9.9968E-07 | -4.6539E-08 |
| 2 | -2.00361 | 1.6677E-03 | -7.3787E-05 | 6.9476E-06 | -5.1297E-07 | 2.8092E-08 |
| 6 | -0.58068 | 3.4004E-04 | -1.3671E-05 | 3.1281E-06 | 2.7801E-07 | -4.7868E-09 |
| 7 | -19.9984 | 8.013E-04 | 6.4856E-05 | -1.5541E-05 | 2.5029E-06 | -1.186E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.979 | mm | 0.0399 | printed | Table 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The display stands a little behind the image of a far screen: the lens is sharp for a screen at
  about 0.7 m. The patent gives no distance.
- The patent numbers the surfaces 1 to 5, 12, 13, 6 to 11. Here they are numbered in the order of
  the light.
- The table was read by an AI from the text of the patent and traced before it was taken.
