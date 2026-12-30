# Wide-angle lens with low distortion, 6 elements, 3.108 mm

- lens: US10495856B2/table-8
- source: US10495856B2
- example: Example 6, table 8 in text.md (aspheres in table 9)
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.108
- f_number: 2.2
- half_field_deg: 61.0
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
- Stop: surface 7.
- F-number 2.2 (focal length divided by entrance pupil diameter).
- Half field: 61 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.838 | 2 | 1.535 / 56.197 | asphere |
| 2 | 3.719 | 4.56 | air | asphere |
| 3 | -15.872 | 1.5 | 1.593 / 68.327 |  |
| 4 | 6.143 | 5.488 | air |  |
| 5 | 13.277 | 3.698 | 1.804 / 46.568 |  |
| 6 | -24.078 | 6.068 | air |  |
| 7 | infinity | 0.521 | air | stop |
| 8 | 10.355 | 4.842 | 1.593 / 68.327 |  |
| 9 | -4.269 | 0.5 | 1.805 / 25.477 |  |
| 10 | -18.353 | 3.002 | air |  |
| 11 | infinity | 2 | 1.535 / 56.197 | asphere |
| 12 | -6.28 | 0.5 | air | asphere |
| 13 | infinity | 0.5 | 1.517 / 64.212 | cover glass |
| 14 | infinity | 3.8 | air |  |
| 15 | infinity | 0.5 | 1.516 / 64.115 | cover glass |
| 16 | infinity | 0.524 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -7.1760039E-04 | 5.8571777E-06 | -2.6662565E-08 | 0 |
| 2 | -0.684 | -7.6245193E-04 | -1.3844439E-05 | 0 | 0 |
| 11 | 0 | -1.6043909E-03 | -8.9672951E-05 | 0 | 0 |
| 12 | 0 | -3.3100516E-04 | -7.2568246E-05 | 1.5450388E-06 | -6.4094387E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.108 | mm | 0.0124 | printed | table 28 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
