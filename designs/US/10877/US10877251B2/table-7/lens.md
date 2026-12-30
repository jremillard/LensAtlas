# Wide-angle lens, 6 elements, 1.061 mm, f/2.03

- lens: US10877251B2/table-7
- source: US10877251B2
- example: Table 4-1, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.061
- f_number: 2.03
- half_field_deg: 88
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Sony Corporation from the patent "Imaging lens". It has 6 elements and 10
aspheric surfaces. The focal length is 1.061 mm at f/2.03, with a half field of 88 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number 2.03 (focal length divided by entrance pupil diameter).
- Half field: 88 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.330 | 1.3 | 1.589 / 61.3 | element 1 |
| 2 | 3.500 | 2.046 | air |  |
| 3 | 1000.000 | 0.75 | 1.544 / 55.5 | element 2, asphere |
| 4 | 1.257 | 1.148 | air | asphere |
| 5 | 100.000 | 1.1 | 1.64 / 23.5 | element 3, asphere |
| 6 | -2.746 | 0.2 | air | asphere |
| 7 | infinity | 0.1 | air | stop |
| 8 | 9.831 | 1.2 | 1.544 / 55.5 | element 4, asphere |
| 9 | -1.128 | 0.2 | air | asphere |
| 10 | -3.089 | 0.6 | 1.64 / 23.5 | element 5, asphere |
| 11 | 1.774 | 0.2 | air | asphere |
| 12 | 2.278 | 1.45 | 1.544 / 55.5 | element 6, asphere |
| 13 | -1.881 | 0.682 | air | asphere |
| 14 | infinity | 0.7 | 1.5168 / 64.2 | filter or cover glass |
| 15 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 6.858E-02 | -1.517E-02 | 2.5965E-04 | 1.1129E-04 |
| 4 | 0 | 1.2726E-01 | 6.6065E-02 | 4.5096E-02 | -9.4319E-02 |
| 5 | 0 | 2.4404E-02 | -3.5869E-03 | 5.4973E-03 | -1.6654E-02 |
| 6 | 0 | 6.1061E-02 | -2.5347E-02 | -2.674E-02 | 1.9365E-02 |
| 8 | 0 | 4.9856E-02 | -1.3287E-01 | 1.4035E-01 | -2.8293E-01 |
| 9 | 0 | 1.3393E-01 | -5.8046E-02 | 1.1016E-02 | 1.8014E-02 |
| 10 | 0 | -1.3314E-01 | -1.4061E-02 | 2.9945E-02 | -2.4003E-02 |
| 11 | 0 | -2.1252E-01 | 9.2328E-02 | -3.5026E-02 | 4.7523E-03 |
| 12 | 0 | -1.5568E-02 | -2.0091E-03 | 2.2501E-03 | -5.4918E-04 |
| 13 | 0 | 6.0002E-02 | 3.4173E-02 | -1.1294E-02 | 1.6704E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.061 | mm | 0.00424 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
