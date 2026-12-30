# Wide-angle lens with low distortion, 8 elements, 2.81 mm

- lens: US10495856B2/table-24
- source: US10495856B2
- example: Example 14, table 24 in text.md (aspheres in table 25)
- type: wide-angle lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.81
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
| 1 | 7.761 | 1 | 1.689 / 52.782 | asphere |
| 2 | 2.902 | 2.947 | air | asphere |
| 3 | infinity | 0.75 | 1.593 / 68.695 |  |
| 4 | 4.604 | 2.764 | air |  |
| 5 | 17.675 | 2.191 | 1.586 / 60.714 |  |
| 6 | -17.675 | 0.1 | air |  |
| 7 | 6.255 | 1.894 | 1.713 / 53.868 |  |
| 8 | infinity | 3.365 | air |  |
| 9 | infinity | 0.05 | air | stop |
| 10 | 12.906 | 1.978 | 1.593 / 68.695 |  |
| 11 | -2.2 | 0.4 | 1.728 / 28.315 |  |
| 12 | -9.739 | 1.706 | air |  |
| 13 | -14.561 | 1.688 | 1.535 / 56.197 | asphere |
| 14 | -5.915 | 0.1 | air | asphere |
| 15 | 3.599 | 1.019 | 1.535 / 56.197 | asphere |
| 16 | 4.035 | 0.254 | air | asphere |
| 17 | infinity | 0.254 | 1.517 / 64.212 | cover glass |
| 18 | infinity | 1 | air |  |
| 19 | infinity | 0.4 | 1.517 / 64.167 | cover glass |
| 20 | infinity | 0.151 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.4197006E-03 | 4.7327687E-06 | 3.4615728E-08 | -2.2357752E-09 |
| 2 | -0.863 | -2.6995035E-04 | -1.9486976E-04 | 2.9603264E-06 | 0 |
| 13 | 0 | 5.3478211E-03 | -1.9948009E-03 | 0 | 0 |
| 14 | -16.256 | -1.0581926E-02 | -5.2026403E-04 | -2.1637163E-05 | 0 |
| 15 | 0 | -2.1284219E-02 | -1.0888169E-03 | 0 | 0 |
| 16 | 0 | -2.6187705E-02 | 1.623308E-03 | -8.873256E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.81 | mm | 0.0112 | printed | table 28 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the F-number and the field of this example.
- The table was read by an AI from the text of the patent and traced before it was taken.
