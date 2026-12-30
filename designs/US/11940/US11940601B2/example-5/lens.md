# Wide-angle lens, 7 elements, 1.63 mm, f/2.6

- lens: US11940601B2/example-5
- source: US11940601B2
- example: Example 5, in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.63
- f_number: 2.6
- half_field_deg: 77
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
assembly". It has 7 elements and 12 aspheric surfaces. The focal length is 1.63 mm at f/2.6, with a
half field of 77 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.553 behind surface 6, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 77.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -8.8246 | 0.5594 | 1.54 / 55.7 | element 1, asphere |
| 2 | 4.6715 | 0.8841 | air | asphere |
| 3 | 3.0948 | 0.4826 | 1.54 / 55.7 | element 2, asphere |
| 4 | 1.2965 | 0.9302 | air | asphere |
| 5 | 2.6202 | 0.659 | 1.73 / 28.3 | element 3 |
| 6 | 81.2512 | 0.5398 | air |  |
| 7 | 2.9314 | 0.634 | 1.55 / 56.1 | element 4, asphere |
| 8 | -1.7694 | 0.025 | air | asphere |
| 9 | -3.6954 | 0.2804 | 1.68 / 19.2 | element 5, asphere |
| 10 | 2132.7484 | 0.0861 | air | asphere |
| 11 | 21.7007 | 0.5189 | 1.55 / 56.1 | element 6, asphere |
| 12 | -2.9277 | 0.3851 | air | asphere |
| 13 | 2.591 | 0.4886 | 1.54 / 55.7 | element 7, asphere |
| 14 | 1.1133 | 0.1768 | air | asphere |
| 15 | infinity | 0.21 | 1.52 / 64.2 |  |
| 16 | infinity | 0.64 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 9.2455E-03 | -4.2726E-04 | 1.2424E-05 | -1.2436E-07 | 0 | 0 | 0 |
| 2 | -2.5296 | 7.4171E-03 | 5.9192E-04 | 2.1472E-04 | 0 | 0 | 0 | 0 |
| 3 | -0.3074 | 2.1867E-02 | -2.3073E-02 | 4.1783E-03 | -2.4493E-04 | 0 | 0 | 0 |
| 4 | -0.3056 | 6.0656E-02 | -8.8396E-03 | -2.7434E-02 | 6.2037E-03 | 0 | 0 | 0 |
| 7 | -116.8603 | 3.5705E-01 | -2.1827E+00 | -1.3342E-01 | 5.1454E+01 | -3.1319E+02 | 7.9124E+02 | -7.9325E+02 |
| 8 | 4.6953 | -2.0007E+00 | 1.2949E+01 | -5.7566E+01 | 1.6875E+02 | -3.0771E+02 | 3.063E+02 | -1.2217E+02 |
| 9 | 25.9201 | -1.5014E+00 | 9.8808E+00 | -3.9492E+01 | 1.0515E+02 | -1.6583E+02 | 1.2648E+02 | -2.1007E+01 |
| 10 | -292508180.991 | 2.0842E-01 | -8.116E-01 | 2.433E+00 | -4.1236E+00 | 4.9232E+00 | -4.4588E+00 | 2.1088E+00 |
| 11 | -55.7896 | 1.4314E-01 | -7.4937E-01 | 8.6965E-01 | -2.9651E-01 | 0 | 0 | 0 |
| 12 | 6.9164 | -1.6345E-01 | 3.7055E-01 | -4.6355E-01 | 8.2606E-03 | 6.1551E-01 | -5.4291E-01 | 2.1657E-01 |
| 13 | -32.8482 | -5.3281E-01 | 7.0126E-02 | 9.392E-01 | -1.7969E+00 | 1.5185E+00 | -5.9527E-01 | 8.8217E-02 |
| 14 | -0.5635 | -7.6585E-01 | 8.0403E-01 | -7.1494E-01 | 4.3126E-01 | -1.6901E-01 | 3.8026E-02 | -3.7504E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.63 | mm | 0.00652 | printed | lens table of Example 5 in text.md |
| f_element1 | focal length of element 1 in air |  | -5.6 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| f_element2 | focal length of element 2 in air |  | -4.58 | mm | 0.0366 | printed | lens table of Example 5 in text.md |
| f_element3 | focal length of element 3 in air |  | 3.67 | mm | 0.0294 | printed | lens table of Example 5 in text.md |
| f_element4 | focal length of element 4 in air |  | 2.12 | mm | 0.017 | printed | lens table of Example 5 in text.md |
| f_element5 | focal length of element 5 in air |  | -5.43 | mm | 0.0434 | printed | lens table of Example 5 in text.md |
| f_element6 | focal length of element 6 in air |  | 4.76 | mm | 0.0381 | printed | lens table of Example 5 in text.md |
| f_element7 | focal length of element 7 in air |  | -4.11 | mm | 0.0329 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 1.61958). The
  patent means something else, or the number was misread.
- Space behind surface 6: the patent prints 0.553 up to the stop and -0.0132 from there, together
  0.5398. The file had only the first number.
