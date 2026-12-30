# Miniature camera lens, 5 elements

- lens: US11493734B2/table-5
- source: US11493734B2
- example: Table 5, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.06
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Camera lens assembly
including five lenses of +−++− or +−−+− refractive powers". It has 5 elements and 10 aspheric
surfaces. The patent prints no focal length; the table gives 4.989 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.2433 behind surface 2, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 3.24.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.3666 | 0.6889 | 1.55 / 56.1 | element 1, asphere |
| 2 | 7.7719 | 0.248 | air | asphere |
| 3 | 28.7599 | 0.22 | 1.67 / 20.4 | element 2, asphere |
| 4 | 2.9861 | 0.415 | air | asphere |
| 5 | 14.17 | 0.2253 | 1.55 / 56.1 | element 3, asphere |
| 6 | 13.9268 | 0.7707 | air | asphere |
| 7 | 12.1904 | 0.6508 | 1.67 / 20.4 | element 4, asphere |
| 8 | -9.6354 | 0.4204 | air | asphere |
| 9 | -2.6042 | 0.32 | 1.54 / 55.9 | element 5, asphere |
| 10 | 11.1962 | 0.8608 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.3368 | -1.3801E-02 | -2.1131E-02 | -8.0836E-03 | 3.0206E-01 | -1.3147E+00 | 2.736236E+00 | -3.1295E+00 | 1.8843E+00 | -4.6788E-01 |
| 2 | -22.9034 | -1.3085E-02 | 1.8363E-01 | -1.422E+00 | 7.5544E+00 | -2.4793E+01 | 5.043902E+01 | -6.174E+01 | 4.1546E+01 | -1.1776E+01 |
| 3 | -95 | -1.7619E-02 | -1.9387E-01 | 3.9205E+00 | -2.637E+01 | 1.0628E+02 | -2.69497E+02 | 4.1919E+02 | -3.654E+02 | 1.367E+02 |
| 4 | 0.1281 | -2.8757E-02 | 1.0633E+00 | -1.1246E+01 | 8.9358E+01 | -4.4546E+02 | 1.390582E+03 | -2.6388E+03 | 2.7811E+03 | -1.2477E+03 |
| 5 | -20.4718 | -1.7449E-01 | -1.3991E-01 | 1.3456E+00 | -4.1793E+00 | 8.6902E+00 | -1.191654E+01 | 1.0266E+01 | -5.0531E+00 | 1.0882E+00 |
| 6 | -18.8968 | -1.6758E-01 | 3.2409E-02 | 2.1393E-01 | -3.964E-01 | 6.6858E-01 | -8.602735E-01 | 6.9044E-01 | -3.1467E-01 | 6.2505E-02 |
| 7 | 51.3171 | -7.8506E-03 | -9.2146E-02 | -5.7568E-02 | 2.8785E-01 | -4.0433E-01 | 2.975801E-01 | -1.2078E-01 | 2.5465E-02 | -2.1735E-03 |
| 8 | 3.543 | 1.7094E-01 | -4.3328E-01 | 5.1262E-01 | -4.3779E-01 | 2.6911E-01 | -1.147372E-01 | 3.1666E-02 | -5.0147E-03 | 3.4264E-04 |
| 9 | -0.2024 | 3.0819E-01 | -9.8215E-01 | 1.1289E+00 | -6.9044E-01 | 2.5381E-01 | -5.813238E-02 | 8.1635E-03 | -6.4603E-04 | 2.2136E-05 |
| 10 | -5.8453 | 5.8854E-02 | -4.2189E-01 | 4.2793E-01 | -2.1599E-01 | 6.487E-02 | -1.219899E-02 | 1.4164E-03 | -9.3026E-05 | 2.6406E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.8608 | mm | 0.1 | printed | last thickness of the lens table in text.md |
| f | focal length |  | 5.06 | mm | 0.0882 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices with two decimals only. That makes the calculated focal length 1.4 %
  short (4.989 instead of 5.06 mm). With the usual indices of these plastics, 1.546 for 1.55 and
  1.666 for 1.67, it is 5.065 mm.
- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 4.989 mm follows from the table.
