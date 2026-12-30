# Wide-angle lens with low distortion, 8 elements, 2.906 mm

- lens: US10495856B2/table-26
- source: US10495856B2
- example: Example 15, table 26 in text.md (aspheres in table 27)
- type: wide-angle lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.906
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
| 1 | 8.756 | 1 | 1.689 / 52.782 | asphere |
| 2 | 3.241 | 3.664 | air | asphere |
| 3 | infinity | 0.75 | 1.593 / 68.695 |  |
| 4 | 5.035 | 2.722 | air |  |
| 5 | 19.539 | 2.388 | 1.640 / 60.214 |  |
| 6 | -19.539 | 0.1 | air |  |
| 7 | 6.175 | 1.86 | 1.729 / 54.669 |  |
| 8 | infinity | 2.851 | air |  |
| 9 | infinity | 0.05 | air | stop |
| 10 | 20.069 | 2.032 | 1.593 / 68.695 |  |
| 11 | -2.2 | 0.4 | 1.728 / 28.315 |  |
| 12 | -9.952 | 1.758 | air |  |
| 13 | -90.588 | 1.075 | 1.535 / 56.197 | asphere |
| 14 | -6.816 | 0.1 | air | asphere |
| 15 | 4.514 | 1.11 | 1.535 / 56.197 | asphere |
| 16 | 3.971 | 0.354 | air | asphere |
| 17 | infinity | 0.254 | 1.517 / 64.212 | cover glass |
| 18 | infinity | 1 | air |  |
| 19 | infinity | 0.4 | 1.517 / 64.167 | cover glass |
| 20 | infinity | 0.136 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -6.6102564E-04 | 4.2358073E-07 | -7.0258413E-09 | -4.3216933E-10 |
| 2 | -0.685 | -2.7055499E-04 | -3.302384E-05 | -2.3760819E-06 | 0 |
| 13 | 0 | 4.9614379E-03 | -2.4100413E-04 | 0 | 0 |
| 14 | -0.436 | 4.1380548E-03 | 2.407508E-04 | -6.7077967E-07 | 0 |
| 15 | 0 | -1.2975846E-02 | 4.2915435E-04 | 0 | 0 |
| 16 | 0 | -1.8188899E-02 | 9.2896076E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.906 | mm | 0.0116 | printed | table 28 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the F-number and the field of this example.
- The table was read by an AI from the text of the patent and traced before it was taken.
