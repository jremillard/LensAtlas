# Wide-angle lens with low distortion, 8 elements, 3.589 mm

- lens: US10495856B2/table-18
- source: US10495856B2
- example: Example 11, table 18 in text.md (aspheres in table 19)
- type: wide-angle lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.589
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
| 1 | 29.801 | 1.5 | 1.620 / 60.374 |  |
| 2 | 86.825 | 0.1 | air |  |
| 3 | 16.109 | 1 | 1.535 / 56.197 | asphere |
| 4 | 2.897 | 3.172 | air | asphere |
| 5 | -12.1 | 0.5 | 1.532 / 48.852 |  |
| 6 | 4.421 | 1.13 | air |  |
| 7 | 26.856 | 1.91 | 1.835 / 42.729 |  |
| 8 | -26.856 | 0.1 | air |  |
| 9 | 5.528 | 4.006 | 1.835 / 42.729 |  |
| 10 | infinity | 1.042 | air |  |
| 11 | infinity | 0.099 | air | stop |
| 12 | 17.963 | 2.394 | 1.595 / 67.834 |  |
| 13 | -2.153 | 0.5 | 1.728 / 28.315 |  |
| 14 | -7.359 | 2.83 | air |  |
| 15 | 11.45 | 2 | 1.535 / 56.197 | asphere |
| 16 | -19.041 | 0.445 | air | asphere |
| 17 | infinity | 0.5 | 1.517 / 64.212 | cover glass |
| 18 | infinity | 1 | air |  |
| 19 | infinity | 0.5 | 1.516 / 64.115 | cover glass |
| 20 | infinity | 0.319 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -1.5799408E-04 | -6.988563E-06 | 2.0042355E-07 | -1.06316E-09 |
| 4 | -1.098 | 2.5730018E-03 | 3.8073122E-05 | -6.4945946E-06 | 0 |
| 15 | 0 | -5.9377403E-03 | 3.3650966E-04 | -6.154825E-05 | 0 |
| 16 | 0 | -5.230857E-03 | 3.4835163E-04 | -4.1520872E-05 | 7.6800442E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.589 | mm | 0.0144 | printed | table 28 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the F-number and the field of this example.
- The table was read by an AI from the text of the patent and traced before it was taken.
