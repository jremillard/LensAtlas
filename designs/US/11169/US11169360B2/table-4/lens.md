# Miniature camera lens, 4 elements, 2.72 mm, f/1.79

- lens: US11169360B2/table-4
- source: US11169360B2
- example: Table 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.72
- f_number: 1.79
- half_field_deg: 41.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD. from the patent "Camera lens assembly
comprising four lenses of +-+-, five lenses of +-+-, six lenses of +-+-+-, or seven lenses of
+-++++-, refractive powers". It has 4 elements and 8 aspheric surfaces. The focal length is 2.72 mm
at f/1.79, with a half field of 41.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.2714 behind surface 1, as printed in the patent.
- F-number 1.79 (focal length divided by entrance pupil diameter).
- Half field: 41.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.1751 | 0.5843 | 1.55 / 56.1 | element 1, asphere |
| 2 | 3.0507 | 0.298 | air | asphere |
| 3 | -119.3581 | 0.2208 | 1.67 / 20.4 | element 2, asphere |
| 4 | 6.1450 | 0.1273 | air | asphere |
| 5 | -4.4773 | 0.4497 | 1.55 / 56.1 | element 3, asphere |
| 6 | -1.4948 | 0.4562 | air | asphere |
| 7 | 1.2066 | 0.3679 | 1.55 / 56.1 | element 4, asphere |
| 8 | 0.7693 | 0.2976 | air | asphere |
| 9 | infinity | 0.3 | 1.52 / 64.2 | filter or cover glass |
| 10 | infinity | 0.3483 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.9857 | -2.0401E-01 | 2.4438E+00 | -2.5724E+01 | 1.5854E+02 | -6.1554E+02 | 1.5051E+03 | -2.2524E+03 | 1.8825E+03 | -6.7478E+02 |
| 2 | 8.3284 | 4.3049E-03 | -1.5059E+00 | 2.3124E+01 | -2.089E+02 | 1.131E+03 | -3.7726E+03 | 7.5744E+03 | -8.3982E+03 | 3.9487E+03 |
| 3 | 99 | -4.1276E-01 | 2.5446E+00 | -4.0011E+01 | 3.2073E+02 | -1.5531E+03 | 4.4996E+03 | -7.382E+03 | 5.8793E+03 | -1.3843E+03 |
| 4 | 50.615 | -2.7704E-01 | 7.7473E-01 | -5.6797E+00 | 2.3376E+01 | -7.1386E+01 | 1.6359E+02 | -2.519E+02 | 2.208E+02 | -8.1028E+01 |
| 5 | -90.4861 | -3.3982E-01 | 1.3402E+00 | -4.1895E+00 | 7.769E+00 | 8.948E-01 | -3.1778E+01 | 6.2057E+01 | -5.6424E+01 | 2.099E+01 |
| 6 | -4.9218 | -6.0364E-01 | 1.7394E+00 | -6.4392E+00 | 2.2938E+01 | -5.8905E+01 | 1.0053E+02 | -1.0289E+02 | 5.6032E+01 | -1.2429E+01 |
| 7 | -4.6359 | -8.3299E-01 | 9.5213E-01 | -7.98E-01 | 5.6145E-01 | -2.9263E-01 | 1.0262E-01 | -2.2618E-02 | 2.8177E-03 | -1.5078E-04 |
| 8 | -3.6781 | -4.6494E-01 | 5.5834E-01 | -4.8945E-01 | 2.9654E-01 | -1.1873E-01 | 2.9739E-02 | -4.2531E-03 | 2.8622E-04 | -4.6651E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.72 | mm | 0.0278 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.667 for 1.67 / 20.4 the focal length is 2.726 mm and the rays meet; with the printed ones it is
  2.698 mm. These finer indices are those of common plastics and glasses with the same Abbe number,
  our choice.
- Rays in the inner 85 percent of the aperture meet within 0.98 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
