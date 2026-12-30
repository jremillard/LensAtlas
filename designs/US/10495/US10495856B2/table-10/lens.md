# Wide-angle lens with low distortion, 6 elements, 2.817 mm

- lens: US10495856B2/table-10
- source: US10495856B2
- example: Example 7, table 10 in text.md (aspheres in table 11)
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.817
- f_number: 2.8
- half_field_deg: 58.0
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
- F-number 2.8 (focal length divided by entrance pupil diameter).
- Half field: 58 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.519 | 1 | 1.618 / 63.417 |  |
| 2 | 3.946 | 1.813 | air |  |
| 3 | 27.844 | 2 | 1.535 / 56.197 | asphere |
| 4 | 3.212 | 3.364 | air | asphere |
| 5 | 6.971 | 3.35 | 1.788 / 47.508 |  |
| 6 | -10.584 | 0.246 | air |  |
| 7 | infinity | 1.639 | air | stop |
| 8 | 32.027 | 3 | 1.618 / 63.417 |  |
| 9 | -2.813 | 0.493 | 1.847 / 23.791 |  |
| 10 | -11.064 | 0.098 | air |  |
| 11 | infinity | 2 | 1.535 / 56.197 | asphere |
| 12 | -4.629 | 0.5 | air | asphere |
| 13 | infinity | 0.5 | 1.517 / 64.212 | cover glass |
| 14 | infinity | 2.816 | air |  |
| 15 | infinity | 0.5 | 1.516 / 64.115 | cover glass |
| 16 | infinity | 0.53 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 6.4316702E-03 | -3.279666E-04 | 1.346379E-05 | -2.8103895E-07 |
| 4 | 0 | 7.0940736E-03 | -5.4003043E-05 | -1.0700945E-04 | 0 |
| 11 | 0 | -2.4701604E-03 | 1.0928823E-04 | -3.6321749E-05 | 0 |
| 12 | 0 | 1.5853367E-03 | 2.0791569E-05 | -1.0089047E-05 | -5.8729574E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.817 | mm | 0.0113 | printed | table 28 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table does not print the thickness of the third lens (surface 5). 3.35 mm is calculated from
  the printed focal length of this lens, which is group 2 (5.823 mm in table 28). With it the focal
  length of the whole lens is 2.822 mm (printed 2.817) and the image distance is right within 0.02
  mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
