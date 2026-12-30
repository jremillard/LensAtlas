# Miniature camera lens, 7 elements, 2.01 mm

- lens: US11940600B2/example-2
- source: US11940600B2
- example: Example 2, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.01
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Camera lens assembly".
It has 7 elements and 14 aspheric surfaces. The focal length is 2.01 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.0618 | 0.3298 | 1.54 / 55.9 | element 1, asphere |
| 2 | 11.4121 | 0.2416 | air | asphere |
| 3 | 1.7191 | 0.3652 | 1.64 / 23.5 | element 2, asphere |
| 4 | 2.5197 | 0.2181 | air | asphere |
| 5 | infinity | 0.0319 | air | stop in the patent, stop |
| 6 | 2.7135 | 0.6893 | 1.55 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | -2.9074 | 0.0773 | air | 6 in the patent, asphere |
| 8 | 42.9926 | 0.24 | 1.67 / 20.4 | 7 in the patent, element 4, asphere |
| 9 | 2.6078 | 0.024 | air | 8 in the patent, asphere |
| 10 | 4.9321 | 0.3419 | 1.55 / 56.1 | 9 in the patent, element 5, asphere |
| 11 | -10.7494 | 0.024 | air | 10 in the patent, asphere |
| 12 | -18.5754 | 0.5865 | 1.55 / 56.1 | 11 in the patent, element 6, asphere |
| 13 | -1.4098 | 0.1948 | air | 12 in the patent, asphere |
| 14 | 1.0306 | 0.4277 | 1.54 / 55.9 | 13 in the patent, element 7, asphere |
| 15 | 0.6541 | 0.5307 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.52 / 64.2 | 15 in the patent |
| 17 | infinity | 0.5213 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -27.9273 | 3.1897E-01 | -3.8237E-01 | 3.452E-01 | -2.2192E-01 | 9.2845E-02 | -2.257E-02 | 2.3943E-03 |
| 2 | -14.1222 | 9.0639E-01 | -1.3545E+00 | 1.9493E+00 | -2.1799E+00 | 1.372E+00 | -5.8443E-01 | 1.8685E-01 |
| 3 | 1.713 | 1.8354E-01 | -5.526E-01 | 1.3495E+00 | -2.9243E+00 | 3.8286E+00 | -3.5535E+00 | 1.8803E+00 |
| 4 | 4.6637 | 1.8408E-01 | -3.2589E-01 | 3.0823E+00 | -1.4495E+01 | 4.0691E+01 | -6.1416E+01 | 4.4452E+01 |
| 6 | 3.3434 | 7.1627E-02 | -7.9409E-01 | 1.1971E+01 | -1.1439E+02 | 6.6144E+02 | -2.369E+03 | 5.0995E+03 |
| 7 | 5.4627 | -4.9681E-01 | 9.8532E-01 | -4.9952E+00 | 1.6643E+01 | -4.2216E+01 | 8.0491E+01 | -1.0055E+02 |
| 8 | -41.2818 | -9.5208E-01 | 2.9751E+00 | -1.6236E+01 | 7.0265E+01 | -2.1974E+02 | 4.6092E+02 | -5.9506E+02 |
| 9 | -36.0002 | -6.9637E-01 | 3.2187E+00 | -1.3187E+01 | 3.6307E+01 | -6.4313E+01 | 7.1818E+01 | -4.7214E+01 |
| 10 | -99 | -3.2607E-01 | 2.6178E+00 | -1.2286E+01 | 3.4759E+01 | -6.1878E+01 | 6.9925E+01 | -4.8576E+01 |
| 11 | 5.4489 | -9.6563E-03 | 9.0054E-01 | -5.4958E+00 | 1.6848E+01 | -3.0592E+01 | 3.4161E+01 | -2.3153E+01 |
| 12 | -99 | -4.3013E-02 | 5.6093E-01 | -3.7799E+00 | 1.2759E+01 | -2.4026E+01 | 2.6838E+01 | -1.7759E+01 |
| 13 | -0.2084 | -3.7468E-01 | 1.7928E+00 | -4.7929E+00 | 8.8952E+00 | -1.0748E+01 | 8.3339E+00 | -3.9631E+00 |
| 14 | -7.7113 | -4.0453E-01 | 5.0066E-01 | -6.7529E-01 | 7.0868E-01 | -5.2887E-01 | 2.4195E-01 | -5.7751E-02 |
| 15 | -3.2473 | -2.2862E-01 | 2.2593E-01 | -1.6948E-01 | 8.9267E-02 | -3.2513E-02 | 7.983E-03 | -1.256E-03 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 0 | 0 |
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 6 | -6.0385E+03 | 3.0144E+03 |
| 7 | 6.8814E+01 | -1.9619E+01 |
| 8 | 4.2381E+02 | -1.2705E+02 |
| 9 | 1.5754E+01 | -1.7554E+00 |
| 10 | 1.8928E+01 | -3.1812E+00 |
| 11 | 8.8038E+00 | -1.4531E+00 |
| 12 | 6.4598E+00 | -1.0015E+00 |
| 13 | 1.0402E+00 | -1.1424E-01 |
| 14 | 5.3637E-03 | 1.0477E-05 |
| 15 | 1.1388E-04 | -4.5119E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.01 | mm | 0.00804 | printed | lens table of Example 2 in text.md |
| f_element1 | focal length of element 1 in air |  | -3.23 | mm | 0.0258 | printed | lens table of Example 2 in text.md |
| f_element2 | focal length of element 2 in air |  | 7.12 | mm | 0.057 | printed | lens table of Example 2 in text.md |
| f_element3 | focal length of element 3 in air |  | 2.69 | mm | 0.0215 | printed | lens table of Example 2 in text.md |
| f_element4 | focal length of element 4 in air |  | -4.18 | mm | 0.0334 | printed | lens table of Example 2 in text.md |
| f_element5 | focal length of element 5 in air |  | 6.24 | mm | 0.0499 | printed | lens table of Example 2 in text.md |
| f_element6 | focal length of element 6 in air |  | 2.76 | mm | 0.0221 | printed | lens table of Example 2 in text.md |
| f_element7 | focal length of element 7 in air |  | -5.53 | mm | 0.0442 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 1.99238),
  `f_element3` (calculated 2.66801). The patent means something else, or the number was misread.
