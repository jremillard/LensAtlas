# Wide-angle lens with low distortion, 8 elements, 3.612 mm

- lens: US10495856B2/table-20
- source: US10495856B2
- example: Example 12, table 20 in text.md (aspheres in table 21)
- type: wide-angle lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.612
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens in four groups for small digital cameras. The patent keeps color errors and
distortion small.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.394 | 2.046 | 1.517 / 64.212 |  |
| 2 | 65.643 | 0.1 | air |  |
| 3 | 11.674 | 1 | 1.535 / 56.197 | asphere |
| 4 | 3.018 | 2.427 | air | asphere |
| 5 | -15.626 | 0.5 | 1.626 / 35.714 |  |
| 6 | 3.436 | 0.969 | air |  |
| 7 | 28.964 | 1.707 | 1.717 / 29.510 |  |
| 8 | -28.964 | 0.1 | air |  |
| 9 | 5.926 | 4.086 | 1.744 / 44.904 |  |
| 10 | -9.043 | 0.642 | air |  |
| 11 | infinity | 1.039 | air | stop |
| 12 | infinity | 2.761 | 1.593 / 68.327 |  |
| 13 | -2.941 | 0.4 | 1.805 / 25.477 |  |
| 14 | -15.844 | 0.273 | air |  |
| 15 | 9.671 | 1.902 | 1.535 / 56.197 | asphere |
| 16 | -7.341 | 0.5 | air | asphere |
| 17 | infinity | 0.5 | 1.517 / 64.212 | cover glass |
| 18 | infinity | 3.2 | air |  |
| 19 | infinity | 0.5 | 1.516 / 64.115 | cover glass |
| 20 | infinity | 0.527 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.3859763E-03 | -5.1767318E-05 | 6.418837E-07 | 6.3070083E-09 |
| 4 | -0.812 | 4.1495129E-03 | 2.8498408E-04 | -1.3351761E-06 | 0 |
| 15 | 0 | -2.0431411E-03 | 6.3908056E-05 | -1.7719234E-06 | 0 |
| 16 | 0 | 5.900512E-04 | -4.0197967E-05 | 2.7564179E-06 | -5.0501359E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.612 | mm | 0.0144 | printed | table 28 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the F-number and the field of this example.
- The table was read by an AI from the text of the patent and traced before it was taken.
