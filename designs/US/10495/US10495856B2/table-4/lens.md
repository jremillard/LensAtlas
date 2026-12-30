# Wide-angle lens with low distortion, 7 elements, 5.677 mm

- lens: US10495856B2/table-4
- source: US10495856B2
- example: Example 4, table 4 in text.md (aspheres in table 5)
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.677
- f_number: 2.9
- half_field_deg: 55.0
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
- F-number 2.9 (focal length divided by entrance pupil diameter).
- Half field: 55 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.131 | 2 | 1.535 / 56.197 | asphere |
| 2 | 6.969 | 8.38 | air | asphere |
| 3 | -29.861 | 1.3 | 1.717 / 47.920 |  |
| 4 | 9.612 | 4.437 | air |  |
| 5 | 24.597 | 3.477 | 1.804 / 46.568 |  |
| 6 | -52.774 | 0.1 | air |  |
| 7 | 9.801 | 3.221 | 1.835 / 42.729 |  |
| 8 | 28.62 | 6.471 | air |  |
| 9 | infinity | 0.1 | air | stop |
| 10 | infinity | 2.592 | 1.589 / 61.248 |  |
| 11 | -3.44 | 0.5 | 1.728 / 28.315 |  |
| 12 | -18.296 | 5.839 | air |  |
| 13 | 27.18 | 4.434 | 1.535 / 56.197 | asphere |
| 14 | -8.879 | 0.5 | air | asphere |
| 15 | infinity | 0.5 | 1.517 / 64.212 | cover glass |
| 16 | infinity | 5.627 | air |  |
| 17 | infinity | 0.4 | 1.517 / 64.167 | cover glass |
| 18 | infinity | 0.125 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 4.7691987E-05 | -1.5149859E-07 | 8.4974428E-11 | 8.7029649E-13 |
| 2 | -1.016 | 1.5280021E-04 | -7.9507793E-08 | 2.511845E-08 | -4.3143663E-10 |
| 13 | 0 | -1.6026674E-04 | 2.0233699E-06 | 0 | 0 |
| 14 | 0 | 2.5564672E-04 | 2.0438614E-06 | -2.6426067E-08 | 7.6780523E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.677 | mm | 0.0227 | printed | table 28 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints "conic = 1.016" for surface 2. With it the image is blurred by 0.1 to 0.5 mm away
  from the axis; with -1.016 it is sharp. All other conics of this patent are negative too, so the
  minus sign is lost.
- The table was read by an AI from the text of the patent and traced before it was taken.
