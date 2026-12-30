# Telephoto lens for phones, 5 elements, 20.094 mm, f/2.8

- lens: US11333850B2/example-3
- source: US11333850B2
- example: Example 3, tables 7 to 9 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20.094
- f_number: 2.8
- half_field_deg: 7.37
- wavelength_um: 0.5876
- reading: AI

## Description

A narrow-angle lens by AAC Optics for a phone.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number 2.8 (focal length divided by entrance pupil diameter).
- Half field: 7.37 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.1014 | 1.635 | 1.5831 / 59.39 | asphere |
| 2 | 187.6223 | 0.696 | air | asphere |
| 3 | infinity | 3.943 | air | stop |
| 4 | -20.22 | 0.421 | 1.6713 / 19.24 | asphere |
| 5 | 6.8171 | 0.05 | air | asphere |
| 6 | 4.1935 | 2.558 | 1.5445 / 55.99 | asphere |
| 7 | 5.8334 | 1.726 | air | asphere |
| 8 | 16.5112 | 1.193 | 1.6150 / 25.92 | asphere |
| 9 | -4.0286 | 0.05 | air | asphere |
| 10 | -3.9286 | 0.45 | 1.5445 / 55.99 | asphere |
| 11 | 19.5768 | 0.8 | air | asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.17 | cover glass |
| 13 | infinity | 4.548 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.0123E-05 | 9.7342E-07 | -3.09E-08 | 0 | 0 | 0 |
| 2 | 0 | 3.2596E-04 | -5.4355E-06 | 4.5312E-08 | 0 | 0 | 0 |
| 4 | 0 | 2.5804E-02 | -7.7186E-03 | 1.2008E-03 | -7.2527E-05 | -4.6726E-06 | 6.1092E-07 |
| 5 | 0 | 2.2894E-02 | 1.9566E-03 | -5.5039E-03 | 2.1376E-03 | -3.5489E-04 | 2.1483E-05 |
| 6 | 0 | -6.2052E-03 | 1.067E-02 | -6.7816E-03 | 2.1963E-03 | -3.402E-04 | 1.9613E-05 |
| 7 | 0 | -2.3604E-03 | 2.1148E-03 | -3.6349E-05 | -6.5045E-05 | 5.6013E-05 | -7.8989E-06 |
| 8 | 0 | -7.2766E-03 | 1.6612E-03 | -1.248E-03 | 5.0487E-04 | -1.1178E-04 | 9.7921E-06 |
| 9 | 1.3096 | -2.9148E-02 | 2.5603E-02 | -1.2084E-02 | 3.3382E-03 | -4.9705E-04 | 3.1405E-05 |
| 10 | 0 | -3.5248E-02 | 3.3031E-02 | -1.5531E-02 | 4.224E-03 | -6.0804E-04 | 3.6994E-05 |
| 11 | 72.624 | -7.0555E-03 | 3.5964E-03 | -1.6877E-03 | 4.1168E-04 | -4.9432E-05 | 2.0595E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20.094 | mm | 0.0804 | printed | table 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
