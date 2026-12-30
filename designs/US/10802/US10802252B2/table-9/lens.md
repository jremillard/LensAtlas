# Miniature camera lens, 6 elements, 3.799 mm, f/2.2

- lens: US10802252B2/table-9
- source: US10802252B2
- example: Table 9, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.799
- f_number: 2.2
- half_field_deg: 38.465
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.799 mm at f/2.2, with a half field of
38.465 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.075 behind surface 1, as printed in the patent.
- F-number 2.2 (focal length divided by entrance pupil diameter).
- Half field: 38.465 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.2364 | 0.266 | 1.5352 / 56.09 | element 1, asphere |
| 2 | 2.8373 | 0.074 | air | asphere |
| 3 | 2.0219 | 0.23 | 1.5352 / 56.09 | element 2, asphere |
| 4 | 1.9402 | 0.097 | air | asphere |
| 5 | 2.1869 | 0.229 | 1.9591 / 17.47 | element 3, asphere |
| 6 | 1.6756 | 0.076 | air | asphere |
| 7 | 1.4712 | 0.385 | 1.5352 / 56.09 | element 4, asphere |
| 8 | 5.1282 | 0.565 | air | asphere |
| 9 | -9.5085 | 0.347 | 1.5352 / 56.09 | element 5, asphere |
| 10 | -1.8596 | 1.093 | air | asphere |
| 11 | -6.1130 | 0.23 | 1.5352 / 56.09 | element 6, asphere |
| 12 | 1.9400 | 0.152 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 | filter or cover glass |
| 14 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.55956 | -2.3081E-02 | -1.4402E-02 | 1.3019E-01 | -1.1112E-01 | 3.7801E-02 | -1.6318E-02 | -1.2842E-02 |
| 2 | 3.0956 | -1.0322E-01 | 2.108E-02 | 1.5063E-01 | -1.4623E-01 | -7.7946E-02 | -1.9717E-01 | 1.3174E-01 |
| 3 | 0.92577 | -6.5238E-02 | -8.488E-02 | 1.4076E-01 | -1.82E-01 | -2.8361E-01 | -6.5967E-02 | 1.5091E-01 |
| 4 | 1.1077 | -1.1714E-01 | -9.4901E-02 | -1.9513E-01 | 5.7197E-02 | -1.0609E-01 | 4.5776E-02 | 3.7897E-01 |
| 5 | -2.0615 | -2.475E-01 | 5.3927E-03 | -1.4242E-01 | 2.2555E-02 | 1.689E-01 | 1.8765E-01 | -2.1681E-01 |
| 6 | -1.4112 | -2.984E-01 | 9.995E-02 | -3.7897E-02 | 1.4817E-02 | -1.439E-02 | -2.0116E-02 | -1.4984E-02 |
| 7 | -3.6173 | 9.2852E-03 | 1.53E-01 | -3.7801E-01 | 1.1021E+00 | -1.782E+00 | 1.4319E+00 | -4.7233E-01 |
| 8 | 19.729 | 1.2379E-02 | 7.0266E-03 | -3.3135E-02 | 1.1658E-01 | 3.3062E-02 | -1.4468E-01 | 2.7587E-02 |
| 9 | 14.381 | 1.393E-04 | -6.7903E-02 | 5.6804E-02 | -9.8105E-02 | 1.5402E-01 | -1.4499E-01 | 4.0692E-02 |
| 10 | -0.61091 | 5.7928E-02 | -3.4556E-02 | 2.8793E-02 | 5.1495E-02 | -5.8391E-02 | 2.4734E-02 | -4.459E-03 |
| 11 | 4.8091 | -3.3575E-01 | 2.0541E-01 | -5.9963E-02 | 1.1611E-02 | -1.6366E-03 | 1.4259E-04 | -4.745E-06 |
| 12 | -13.919 | -1.662E-01 | 7.7737E-02 | -2.6162E-02 | 6.2824E-03 | -1.048E-03 | 1.0547E-04 | -4.6667E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.799 | mm | 0.0152 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.465 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, 9, 10, 11, 12, 15, 16.
