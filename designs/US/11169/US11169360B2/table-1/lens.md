# Miniature camera lens, 4 elements, 2.72 mm, f/1.79

- lens: US11169360B2/table-1
- source: US11169360B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.72
- f_number: 1.79
- half_field_deg: 41.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD. from the patent "Camera lens assembly
comprising four lenses of +-+-, five lenses of +-+-, six lenses of +-+-+-, or seven lenses of
+-++++-, refractive powers". It has 4 elements and 8 aspheric surfaces. The focal length is 2.72 mm
at f/1.79, with a half field of 41.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.271 behind surface 1, as printed in the patent.
- F-number 1.79 (focal length divided by entrance pupil diameter).
- Half field: 41.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.1755 | 0.6152 | 1.55 / 56.1 | element 1, asphere |
| 2 | 3.0253 | 0.278 | air | asphere |
| 3 | -96.5970 | 0.22 | 1.67 / 20.4 | element 2, asphere |
| 4 | 6.3315 | 0.126 | air | asphere |
| 5 | -4.4811 | 0.4504 | 1.55 / 56.1 | element 3, asphere |
| 6 | -1.4917 | 0.4524 | air | asphere |
| 7 | 1.2218 | 0.367 | 1.55 / 56.1 | element 4, asphere |
| 8 | 0.7729 | 0.3367 | air | asphere |
| 9 | infinity | 0.3 | 1.52 / 64.2 | filter or cover glass |
| 10 | infinity | 0.3042 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.9922 | -2.0491E-01 | 2.4453E+00 | -2.5853E+01 | 1.5996E+02 | -6.2323E+02 | 1.5285E+03 | -2.2931E+03 | 1.9207E+03 | -6.8977E+02 |
| 2 | 7.6291 | 1.9359E-03 | -1.3597E+00 | 2.0422E+01 | -1.849E+02 | 1.0098E+03 | -3.4171E+03 | 6.986E+03 | -7.91E+03 | 3.8058E+03 |
| 3 | -99 | -4.2629E-01 | 2.8164E+00 | -4.4648E+01 | 3.7011E+02 | -1.887E+03 | 5.8946E+03 | -1.0862E+04 | 1.0618E+04 | -4.0888E+03 |
| 4 | 54.6114 | -2.9015E-01 | 1.0328E+00 | -8.2574E+00 | 3.9728E+01 | -1.3769E+02 | 3.3493E+02 | -5.2491E+02 | 4.647E+02 | -1.7409E+02 |
| 5 | -98.6205 | -3.4369E-01 | 1.2764E+00 | -3.1943E+00 | 1.6603E+00 | 2.3807E+01 | -8.5133E+01 | 1.3594E+02 | -1.1209E+02 | 3.8597E+01 |
| 6 | -4.9748 | -6.0313E-01 | 1.6747E+00 | -5.8772E+00 | 2.0478E+01 | -5.2559E+01 | 9.0899E+01 | -9.4501E+01 | 5.2161E+01 | -1.1694E+01 |
| 7 | -4.7012 | -8.5236E-01 | 9.8531E-01 | -8.3368E-01 | 5.9184E-01 | -3.1146E-01 | 1.1035E-01 | -2.4584E-02 | 3.0968E-03 | -1.6761E-04 |
| 8 | -3.7295 | -4.7087E-01 | 5.688E-01 | -5.0103E-01 | 3.0421E-01 | -1.2153E-01 | 3.0137E-02 | -4.1937E-03 | 2.6005E-04 | -2.3079E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.72 | mm | 0.0281 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.667 for 1.67 / 20.4 the focal length is 2.725 mm and the rays meet; with the printed ones it is
  2.698 mm. These finer indices are those of common plastics and glasses with the same Abbe number,
  our choice.
