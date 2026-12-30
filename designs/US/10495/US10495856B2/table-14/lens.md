# Wide-angle lens with low distortion, 6 elements, 3.965 mm

- lens: US10495856B2/table-14
- source: US10495856B2
- example: Example 9, table 14 in text.md (aspheres in table 15)
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.965
- f_number: 2.2
- half_field_deg: 46.0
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
- Half field: 46 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.379 | 1.78 | 1.535 / 56.197 | asphere |
| 2 | 3.799 | 3.16 | air | asphere |
| 3 | 87.56 | 1.049 | 1.593 / 68.327 |  |
| 4 | 6.42 | 4.117 | air |  |
| 5 | 13.366 | 5.341 | 1.835 / 42.729 |  |
| 6 | -21.147 | 4.861 | air |  |
| 7 | infinity | 0.091 | air | stop |
| 8 | 13.28 | 3.686 | 1.595 / 67.834 |  |
| 9 | -4.201 | 0.838 | 1.728 / 28.315 |  |
| 10 | -73.127 | 1.385 | air |  |
| 11 | infinity | 1.78 | 1.535 / 56.197 | asphere |
| 12 | -5.678 | 0.445 | air | asphere |
| 13 | infinity | 0.445 | 1.517 / 64.212 | cover glass |
| 14 | infinity | 3.56 | air |  |
| 15 | infinity | 0.445 | 1.516 / 64.115 | cover glass |
| 16 | infinity | 2.631 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.6702579E-04 | -1.3994624E-06 | 3.8281534E-08 | -2.3905981E-10 |
| 2 | -0.997 | 6.2902761E-04 | -1.3766302E-05 | -3.3998898E-07 | 0 |
| 11 | 0 | -1.8009389E-03 | 3.7255256E-05 | -8.6418952E-06 | 0 |
| 12 | 0 | -4.0478852E-05 | -2.4555063E-05 | 9.0122395E-07 | -3.1506908E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.965 | mm | 0.0159 | printed | table 28 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
