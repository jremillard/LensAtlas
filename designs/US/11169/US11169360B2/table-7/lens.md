# Miniature camera lens, 4 elements, 2.73 mm, f/1.79

- lens: US11169360B2/table-7
- source: US11169360B2
- example: Table 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.73
- f_number: 1.79
- half_field_deg: 41.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD. from the patent "Camera lens assembly
comprising four lenses of +-+-, five lenses of +-+-, six lenses of +-+-+-, or seven lenses of
+-++++-, refractive powers". It has 4 elements and 8 aspheric surfaces. The focal length is 2.73 mm
at f/1.79, with a half field of 41.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.2715 behind surface 1, as printed in the patent.
- F-number 1.79 (focal length divided by entrance pupil diameter).
- Half field: 41.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.1742 | 0.5964 | 1.55 / 56.1 | element 1, asphere |
| 2 | 2.9625 | 0.2787 | air | asphere |
| 3 | 19.8494 | 0.22 | 1.67 / 20.4 | element 2, asphere |
| 4 | 4.7289 | 0.1307 | air | asphere |
| 5 | -4.6110 | 0.4446 | 1.55 / 56.1 | element 3, asphere |
| 6 | -1.5701 | 0.4435 | air | asphere |
| 7 | 1.2577 | 0.3959 | 1.55 / 56.1 | element 4, asphere |
| 8 | 0.8082 | 0.3631 | air | asphere |
| 9 | infinity | 0.3 | 1.52 / 64.2 | filter or cover glass |
| 10 | infinity | 0.2772 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.9606 | -2.0799E-01 | 2.5151E+00 | -2.6126E+01 | 1.588E+02 | -6.0733E+02 | 1.463E+03 | -2.1579E+03 | 1.7791E+03 | -6.2956E+02 |
| 2 | 4.5176 | -1.2438E-02 | -3.8291E-01 | 3.787E+00 | -2.6344E+01 | 1.1138E+02 | -3.0523E+02 | 5.2385E+02 | -5.1808E+02 | 2.2498E+02 |
| 3 | -99 | -4.1376E-01 | 2.7829E+00 | -4.3964E+01 | 3.5932E+02 | -1.7929E+03 | 5.433E+03 | -9.5843E+03 | 8.7582E+03 | -2.9843E+03 |
| 4 | 9.6033 | -2.4784E-01 | 5.8699E-01 | -2.6935E+00 | 6.009E-01 | 3.2454E+01 | -1.2703E+02 | 2.3616E+02 | -2.3007E+02 | 9.5181E+01 |
| 5 | -48.1845 | -2.6484E-01 | 8.1007E-01 | 3.654E-01 | -1.7767E+01 | 9.3578E+01 | -2.4461E+02 | 3.5758E+02 | -2.8224E+02 | 9.3712E+01 |
| 6 | -5.2329 | -6.3395E-01 | 1.8896E+00 | -7.3391E+00 | 2.7014E+01 | -7.0559E+01 | 1.2122E+02 | -1.2461E+02 | 6.8249E+01 | -1.5253E+01 |
| 7 | -4.2011 | -8.3833E-01 | 9.6366E-01 | -8.4794E-01 | 6.3885E-01 | -3.5308E-01 | 1.2984E-01 | -2.9836E-02 | 3.8674E-03 | -2.1527E-04 |
| 8 | -3.8224 | -4.2548E-01 | 4.7815E-01 | -3.906E-01 | 2.1454E-01 | -7.3373E-02 | 1.3381E-02 | -5.8211E-04 | -1.7672E-04 | 2.0295E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.73 | mm | 0.0376 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.667 for 1.67 / 20.4 the focal length is 2.726 mm and the rays meet; with the printed ones it is
  2.699 mm. These finer indices are those of common plastics and glasses with the same Abbe number,
  our choice.
