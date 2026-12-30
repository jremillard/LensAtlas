# Wide-angle lens with low distortion, 7 elements, 3.478 mm

- lens: US10495856B2/table-16
- source: US10495856B2
- example: Example 10, table 16 in text.md (aspheres in table 17)
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.478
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
- Stop: surface 9.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.661 | 3.084 | 1.487 / 70.420 |  |
| 2 | 45.423 | 0.1 | air |  |
| 3 | 12.855 | 1 | 1.535 / 56.197 | asphere |
| 4 | 2.299 | 2.097 | air | asphere |
| 5 | -15.625 | 0.8 | 1.607 / 56.657 |  |
| 6 | 3.284 | 0.808 | air |  |
| 7 | 4.589 | 4.169 | 1.835 / 42.729 |  |
| 8 | -38.247 | 0.081 | air |  |
| 9 | infinity | 0.075 | air | stop |
| 10 | 6.025 | 5.003 | 1.595 / 67.834 |  |
| 11 | -2.612 | 0.5 | 1.805 / 25.477 |  |
| 12 | -7.472 | 0.1 | air |  |
| 13 | infinity | 2 | 1.535 / 56.197 | asphere |
| 14 | -5.304 | 0.5 | air | asphere |
| 15 | infinity | 0.5 | 1.517 / 64.212 | cover glass |
| 16 | infinity | 3 | air |  |
| 17 | infinity | 0.5 | 1.516 / 64.115 | cover glass |
| 18 | infinity | 0.695 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -5.8257447E-04 | 1.3024687E-05 | -9.2783589E-08 |
| 4 | -0.629 | 1.2029115E-03 | 6.6355931E-05 | 0 |
| 13 | 0 | -5.3031035E-03 | -1.1130846E-04 | 0 |
| 14 | 0 | -8.9671451E-04 | -1.1600274E-04 | 5.794357E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.478 | mm | 0.0139 | printed | table 28 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the F-number and the field of this example.
- The table was read by an AI from the text of the patent and traced before it was taken.
