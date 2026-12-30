# Miniature camera lens, 5 elements, 3.81 mm, f/1.82

- lens: US11561377B2/table-7
- source: US11561377B2
- example: Table 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.81
- f_number: 1.82
- half_field_deg: 40.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 3.81 mm at f/1.82, with a
half field of 40.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 370 from surface 1.
- Stop: 0.3193 behind surface 1, as printed in the patent.
- F-number 1.82 (focal length divided by entrance pupil diameter).
- Half field: 40.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.3392 | 0.6094 | 1.55 / 56.1 | element 1, asphere |
| 2 | 5.6789 | 0.0811 | air | asphere |
| 3 | -50.0000 | 0.23 | 1.67 / 20.4 | element 2, asphere |
| 4 | 4.9917 | 0.2954 | air | asphere |
| 5 | 72.6000 | 0.3782 | 1.55 / 56.1 | element 3, asphere |
| 6 | -16.7209 | 0.5229 | air | asphere |
| 7 | -14.7391 | 0.5377 | 1.55 / 56.1 | element 4, asphere |
| 8 | -1.6588 | 0.4875 | air | asphere |
| 9 | -2.4232 | 0.3082 | 1.54 / 55.9 | element 5, asphere |
| 10 | 2.3905 | 0.3126 | air | asphere |
| 11 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 12 | infinity | 0.3869 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -3.5385E-04 | 5.3073E-02 | -3.7841E-01 | 1.8306E+00 | -5.4898E+00 | 1.0191E+01 | -1.1441E+01 | 7.1016E+00 | -1.8867E+00 |
| 2 | 0 | -1.143E-01 | 1.9523E-02 | 1.0447E+00 | -6.1942E+00 | 2.099E+01 | -4.3818E+01 | 5.433E+01 | -3.6459E+01 | 1.0113E+01 |
| 3 | 0 | -1.3682E-01 | 3.5085E-01 | -1.2814E-01 | 6.908E-01 | -7.7104E+00 | 2.7827E+01 | -4.974E+01 | 4.5286E+01 | -1.6751E+01 |
| 4 | 0 | -4.2626E-02 | 4.403E-01 | -1.5125E+00 | 1.0409E+01 | -4.8319E+01 | 1.3353E+02 | -2.1517E+02 | 1.877E+02 | -6.8093E+01 |
| 5 | 0 | -2.286E-01 | -5.8566E-02 | 9.0843E-01 | -8.2374E+00 | 3.8272E+01 | -1.0603E+02 | 1.7263E+02 | -1.5313E+02 | 5.7436E+01 |
| 6 | 0 | -1.6359E-01 | -4.1448E-02 | -1.1219E-01 | 7.7608E-01 | -2.6143E+00 | 4.8688E+00 | -5.1375E+00 | 2.8593E+00 | -6.2796E-01 |
| 7 | 0 | 1.6176E-02 | -1.3801E-01 | 2.4663E-01 | -3.4715E-01 | 3.3284E-01 | -2.1692E-01 | 8.929E-02 | -2.0142E-02 | 1.8666E-03 |
| 8 | -2.2305 | 8.8639E-02 | -1.3168E-01 | 1.2309E-01 | -2.0848E-02 | -3.5587E-02 | 2.6262E-02 | -8.0071E-03 | 1.1877E-03 | -7.0349E-05 |
| 9 | 0 | -9.7338E-02 | -4.6386E-02 | 1.5029E-01 | -1.0202E-01 | 3.7E-02 | -8.1781E-03 | 1.1122E-03 | -8.6201E-05 | 2.9344E-06 |
| 10 | -1 | -2.3669E-01 | 1.5095E-01 | -7.8105E-02 | 3.0807E-02 | -8.9196E-03 | 1.7896E-03 | -2.3411E-04 | 1.7998E-05 | -6.1552E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.81 | mm | 0.052 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.54 / 55.9,
  1.546 for 1.55 / 56.1, 1.667 for 1.67 / 20.4 the focal length is 3.812 mm and the rays meet; with
  the printed ones it is 3.765 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
- The patent prints A20 of surface 4 without the minus sign. With it the rays meet over nearly the
  whole field, without it they do not.
