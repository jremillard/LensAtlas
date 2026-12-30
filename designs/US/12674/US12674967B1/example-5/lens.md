# Wide-angle lens, 6 elements, 2.36 mm, f/2.2

- lens: US12674967B1/example-5
- source: US12674967B1
- example: Example 5, in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.36
- f_number: 2.2
- half_field_deg: 88
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by an independent inventor from a patent on compact wide-angle lenses. It has 6
elements and 7 aspheric surfaces. The focal length is 2.36 mm at f/2.2, with a half field of 88
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 88 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.335 | 1.216113 | 1.592824 / 68.62 | element 1 |
| 2 | 2.01146 | 2.429828 | air |  |
| 3 | -6.6181 | 1.774297 | 1.634086 / 23.18 | element 2, asphere |
| 4 | -5.6289 | -0.027811 | air | asphere |
| 5 | infinity | 0.1277539 | air |  |
| 6 | 15.7018 | 1.520931 | 1.5928 / 68.35 | element 3 |
| 7 | -3.2641 | 1.066483 | air |  |
| 8 | 12.4695 | 0.6091901 | 1.634086 / 23.18 | element 4, asphere |
| 9 | 2.0734 | 3.132507 | 1.536497 / 55.98 | element 5, asphere |
| 10 | -4.3465 | 0.0977645 | air | asphere |
| 11 | 4.80699 | 0.5915575 | 1.634086 / 23.18 | element 6, asphere |
| 12 | 3.17841 | 0.95 | air | asphere |
| 13 | infinity | 0.5 | 1.516797 / 64.21 | filter |
| 14 | infinity | 0.8606114 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -1.98E-03 | 6.9E-04 | 0 |
| 4 | 0 | 7.036E-03 | 9.45E-04 | 0 |
| 8 | 0 | 1.328E-03 | 0 | 0 |
| 9 | -0.77 | 0 | 0 | 0 |
| 10 | 0 | 4.353E-03 | 2.55E-05 | 0 |
| 11 | 0 | -2.431E-02 | 5.77E-04 | 0 |
| 12 | 0 | -3.217E-02 | 1.406E-03 | -4.72E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.36 | mm | 0.0114 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Printed focal lengths of the groups: front -5.1, middle 4.1, cemented pair 8.05, rear -17.1 mm.
  Image circle 5.92 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
