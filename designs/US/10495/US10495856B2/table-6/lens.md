# Wide-angle lens with low distortion, 7 elements, 3.21 mm

- lens: US10495856B2/table-6
- source: US10495856B2
- example: Example 5, table 6 in text.md (aspheres in table 7)
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.21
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
- Stop: surface 8.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.309 | 1 | 1.593 / 68.327 |  |
| 2 | 3.562 | 1.578 | air |  |
| 3 | 6.509 | 1.35 | 1.535 / 56.197 | asphere |
| 4 | 2.204 | 1.679 | air | asphere |
| 5 | 7.214 | 3.277 | 1.788 / 47.508 |  |
| 6 | -3.289 | 1.673 | 1.723 / 38.022 |  |
| 7 | -7.272 | 1.771 | air |  |
| 8 | infinity | 0.591 | air | stop |
| 9 | 196.216 | 3.382 | 1.593 / 68.327 |  |
| 10 | -3.15 | 0.448 | 1.805 / 25.477 |  |
| 11 | -13.571 | 0.031 | air |  |
| 12 | infinity | 2.166 | 1.535 / 56.197 | asphere |
| 13 | -3.849 | 0.5 | air | asphere |
| 14 | infinity | 0.5 | 1.517 / 64.212 | cover glass |
| 15 | infinity | 2 | air |  |
| 16 | infinity | 0.5 | 1.516 / 64.115 | cover glass |
| 17 | infinity | 1.581 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 3.728039E-03 | -4.8444718E-04 | 2.3994773E-05 | -6.4494038E-07 |
| 4 | -0.956 | 8.4249798E-03 | -1.3112074E-03 | 4.7093472E-05 | -7.9505389E-07 |
| 12 | 0 | -2.3803132E-03 | 2.8665103E-05 | -2.3818169E-05 | 0 |
| 13 | 0 | 2.291451E-03 | 4.3563804E-05 | -4.8893737E-06 | -2.4643699E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.21 | mm | 0.0128 | printed | table 28 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the F-number and the field of this example.
- The table was read by an AI from the text of the patent and traced before it was taken.
