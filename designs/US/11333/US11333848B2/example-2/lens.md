# Miniature camera lens, 4 elements, 3.64 mm, f/2.28

- lens: US11333848B2/example-2
- source: US11333848B2
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.64
- f_number: 2.28
- half_field_deg: 38.395
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Four-piece optical lens
system". It has 4 elements and 8 aspheric surfaces. The focal length is 3.64 mm at f/2.28, with a
half field of 38.395 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2.28 (focal length divided by entrance pupil diameter).
- Half field: 38.395 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.239 | air | stop |
| 2 | 1.348 | 0.786 | 1.54 / 56 | element 1, asphere |
| 3 | 68.370 | 0.055 | air | asphere |
| 4 | -6.094 | 0.221 | 1.66 / 20.37 | element 2, asphere |
| 5 | 25.381 | 0.427 | air | asphere |
| 6 | -2.634 | 1.169 | 1.54 / 56 | element 3, asphere |
| 7 | -1.042 | 0.363 | air | asphere |
| 8 | -2.945 | 0.3 | 1.54 / 56 | element 4, asphere |
| 9 | 1.648 | 0.168 | air | asphere |
| 10 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 11 | infinity | 0.62 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.1435 | 4.7963E-02 | 4.6242E-02 | -1.3897E-01 | 2.2187E-01 | -1.8342E-01 | 1.7905E-04 |
| 3 | -90 | 1.7252E-02 | -2.0286E-01 | -6.8969E-01 | 1.6033E+00 | -9.6693E-01 | -1.7109E-03 |
| 4 | 44.488 | 2.3056E-01 | -3.1943E-01 | -3.4116E-01 | 1.1953E+00 | -6.4491E-01 | -1.0429E-03 |
| 5 | 90 | 2.4756E-01 | -1.0973E-01 | -7.8773E-02 | 9.0647E-01 | -1.5234E+00 | 1.1169E+00 |
| 6 | -17.368 | -1.4586E-01 | -2.1413E-01 | 1.1575E+00 | -3.0438E+00 | 3.7398E+00 | -1.9076E+00 |
| 7 | -4.5588 | -1.6518E-01 | 1.5273E-01 | -1.1745E-01 | 6.441E-02 | -1.6762E-02 | 1.3438E-03 |
| 8 | -26.339 | -1.3901E-01 | 6.0831E-02 | -5.3724E-03 | -1.645E-03 | 4.046E-04 | -2.6221E-05 |
| 9 | -12.803 | -7.3089E-02 | 2.425E-02 | -5.0588E-03 | 4.1274E-04 | 2.1219E-05 | -3.6358E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.64 | mm | 0.0692 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.544 for 1.54 / 56 the
  focal length is 3.647 mm and the rays meet; with the printed ones it is 3.701 mm. These finer
  indices are those of common plastics and glasses with the same Abbe number, our choice.
