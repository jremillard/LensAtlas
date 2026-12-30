# Miniature camera lens, 5 elements, 3.82 mm, f/1.83

- lens: US11561377B2/table-15
- source: US11561377B2
- example: Table 15, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.82
- f_number: 1.83
- half_field_deg: 40.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 3.82 mm at f/1.83, with a
half field of 40.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 370 from surface 1.
- Stop: 0.3223 behind surface 1, as printed in the patent.
- F-number 1.83 (focal length divided by entrance pupil diameter).
- Half field: 40.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.3143 | 0.6173 | 1.55 / 56.1 | element 1, asphere |
| 2 | 5.0203 | 0.0681 | air | asphere |
| 3 | -86.8000 | 0.22 | 1.67 / 20.4 | element 2, asphere |
| 4 | 5.8807 | 0.3604 | air | asphere |
| 5 | 91.1000 | 0.3037 | 1.55 / 56.1 | element 3, asphere |
| 6 | 25.8597 | 0.4123 | air | asphere |
| 7 | -38.5067 | 0.6456 | 1.55 / 56.1 | element 4, asphere |
| 8 | -1.6689 | 0.5246 | air | asphere |
| 9 | -2.4219 | 0.3068 | 1.54 / 55.9 | element 5, asphere |
| 10 | 2.6002 | 0.3084 | air | asphere |
| 11 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 12 | infinity | 0.3828 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -9.5306E-04 | 5.1657E-02 | -3.7904E-01 | 1.8068E+00 | -5.4113E+00 | 9.9855E+00 | -1.1117E+01 | 6.7999E+00 | -1.7784E+00 |
| 2 | 0 | -1.412E-01 | 9.344E-03 | 6.2098E-01 | -2.3629E+00 | 5.132E+00 | -6.1944E+00 | 2.2864E+00 | 2.3858E+00 | -1.9253E+00 |
| 3 | 0 | -1.3577E-01 | 2.6156E-01 | 3.7612E-01 | -8.6048E-01 | -4.1704E+00 | 2.2201E+01 | -4.3915E+01 | 4.1687E+01 | -1.5654E+01 |
| 4 | 0 | -1.2992E-02 | 4.682E-01 | -2.0263E+00 | 1.4766E+01 | -6.7628E+01 | 1.8465E+02 | -2.958E+02 | 2.5748E+02 | -9.3417E+01 |
| 5 | 0 | -2.6401E-01 | -3.7723E-01 | 3.7179E+00 | -2.264E+01 | 8.2931E+01 | -1.9114E+02 | 2.6814E+02 | -2.0965E+02 | 7.0193E+01 |
| 6 | 0 | -2.3148E-01 | 2.7383E-02 | -4.3358E-01 | 2.0715E+00 | -6.1226E+00 | 1.0703E+01 | -1.0916E+01 | 5.97E+00 | -1.3209E+00 |
| 7 | 0 | -1.5022E-03 | -9.3163E-02 | 1.9701E-01 | -3.0301E-01 | 2.9352E-01 | -1.8219E-01 | 6.9845E-02 | -1.4727E-02 | 1.2894E-03 |
| 8 | -2.2979 | 5.1769E-02 | -6.8413E-02 | 6.7548E-02 | 1.7773E-02 | -5.5987E-02 | 3.3322E-02 | -9.4674E-03 | 1.3505E-03 | -7.7883E-05 |
| 9 | 0 | -1.2609E-01 | 1.9689E-02 | 8.4771E-02 | -6.5945E-02 | 2.4833E-02 | -5.5866E-03 | 7.7063E-04 | -6.0677E-05 | 2.1062E-06 |
| 10 | -1 | -2.2494E-01 | 1.4434E-01 | -7.2926E-02 | 2.7294E-02 | -7.3488E-03 | 1.3552E-03 | -1.6243E-04 | 1.1542E-05 | -3.7221E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.82 | mm | 0.0611 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.54 / 55.9,
  1.546 for 1.55 / 56.1, 1.669 for 1.67 / 20.4 the focal length is 3.818 mm and the rays meet; with
  the printed ones it is 3.767 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
