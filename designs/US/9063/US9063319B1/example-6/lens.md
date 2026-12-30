# Miniature camera lens, 6 elements, 5.3 mm, f/2.32

- lens: US9063319B1/example-6
- source: US9063319B1
- example: Example 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.3
- f_number: 2.32
- half_field_deg: 36
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens
assembly, image capturing device and mobile terminal". It has 6 elements and 12 aspheric surfaces.
The focal length is 5.3 mm at f/2.32, with a half field of 36 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2.32 (focal length divided by entrance pupil diameter).
- Half field: 36 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.35 | air | stop |
| 2 | 1.985 | 0.679 | 1.544 / 55.9 | element 1, asphere |
| 3 | -97.576 | 0.095 | air | asphere |
| 4 | 8.714 | 0.269 | 1.634 / 23.8 | element 2, asphere |
| 5 | 2.601 | 0.428 | air | asphere |
| 6 | 7.829 | 0.715 | 1.544 / 55.9 | element 3, asphere |
| 7 | infinity | 0.559 | air | asphere |
| 8 | -2.965 | 0.251 | 1.634 / 23.8 | element 4, asphere |
| 9 | -2.802 | 0.035 | air | asphere |
| 10 | 2.955 | 0.381 | 1.544 / 55.9 | element 5, asphere |
| 11 | 2.296 | 0.455 | air | asphere |
| 12 | 5.782 | 1.163 | 1.530 / 55.8 | element 6, asphere |
| 13 | 2.719 | 0.3 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 | filter or cover glass |
| 15 | infinity | 0.471 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.12768 | -8.3803E-03 | 3.3163E-02 | -6.7474E-02 | 6.4743E-02 | -2.9231E-02 | 4.0844E-03 | -1.0446E-04 |
| 3 | -1 | -3.9349E-02 | 9.6759E-02 | -1.3155E-01 | 1.1182E-01 | -5.7033E-02 | 1.1184E-02 | -1.471E-05 |
| 4 | -40.077 | -1.1695E-01 | 1.8471E-01 | -1.8452E-01 | 1.3424E-01 | -6.5387E-02 | 1.4496E-02 | 1.1523E-04 |
| 5 | -17.837 | 1.2503E-02 | 1.5127E-02 | 2.7988E-03 | -7.8253E-04 | -3.8154E-03 | 3.6849E-03 | -9.4458E-13 |
| 6 | -72.368 | -1.7641E-02 | 1.6113E-02 | -6.1359E-02 | 9.7502E-02 | -8.3246E-02 | 3.8859E-02 | -7.0622E-03 |
| 7 | -1E+00 | -2.7393E-02 | 4.3108E-02 | -7.4725E-02 | 6.1295E-02 | -2.4982E-02 | 4.0233E-03 | 2.2135E-04 |
| 8 | 0.24536 | -2.012E-02 | 2.0705E-01 | -3.283E-01 | 2.5237E-01 | -1.0838E-01 | 2.5571E-02 | -2.6726E-03 |
| 9 | -8.8366 | 1.4075E-02 | 5.8864E-03 | -4.692E-02 | 3.1447E-02 | -5.6323E-03 | -5.7787E-04 | 1.8519E-04 |
| 10 | -9.4452 | 9.4789E-02 | -2.0077E-01 | 1.7709E-01 | -1.1395E-01 | 4.6183E-02 | -1.0445E-02 | 9.8878E-04 |
| 11 | -9.9221 | 2.0937E-02 | -3.45E-02 | 6.906E-03 | 7.7911E-04 | -6.2942E-04 | 1.0654E-04 | -6.1029E-06 |
| 12 | -1 | -1.2379E-01 | 3.4462E-02 | -3.3927E-03 | -1.9254E-04 | 7.4794E-05 | -6.3572E-06 | 1.8435E-07 |
| 13 | -2.1644E+00 | -8.2997E-02 | 2.4327E-02 | -5.9157E-03 | 9.8912E-04 | -9.9061E-05 | 5.2884E-06 | -1.1631E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.3 | mm | 0.0212 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Terms that a line break had cut in the text of the patent were added.
