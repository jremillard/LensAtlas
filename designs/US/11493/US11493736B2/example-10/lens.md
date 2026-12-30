# Miniature camera lens, 7 elements, 3.94 mm

- lens: US11493736B2/example-10
- source: US11493736B2
- example: Example 10, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.94
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging
system". It has 7 elements and 14 aspheric surfaces. The focal length is 3.94 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 3.36.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.7068 | 0.2815 | 1.54 / 55.7 | element 1, asphere |
| 2 | 1.4226 | 0.0916 | air | asphere |
| 3 | 1.6294 | 0.6073 | 1.55 / 64.1 | element 2, asphere |
| 4 | -33.4974 | 0.0391 | air | asphere |
| 5 | 4.3021 | 0.2789 | 1.67 / 20.4 | element 3, asphere |
| 6 | 2.4116 | 0.3216 | air | asphere |
| 7 | -8.3968 | 0.2441 | 1.54 / 55.7 | element 4, asphere |
| 8 | -8.8188 | 0.1806 | air | asphere |
| 9 | 4.178 | 0.27 | 1.67 / 20.4 | element 5, asphere |
| 10 | 5.9876 | 0.3052 | air | asphere |
| 11 | -14679.4906 | 0.6426 | 1.55 / 64.1 | element 6, asphere |
| 12 | 92.4265 | 0.0928 | air | asphere |
| 13 | 2.0026 | 0.7227 | 1.54 / 55.7 | element 7, asphere |
| 14 | 1.3725 | 0.3381 | air | asphere |
| 15 | infinity | 0.21 | 1.52 / 64.2 |  |
| 16 | infinity | 0.4043 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -4.8387 | 5.9248E-02 | -5.5226E-02 | 0 | 0 | 0 | 0 |
| 2 | -0.9417 | -5.5065E-02 | -1.8907E-02 | -1.6149E-02 | -6.7391E-03 | 0 | 0 |
| 3 | -0.0741 | -1.4488E-02 | -5.0824E-03 | 7.8047E-03 | 0 | 0 | 0 |
| 4 | -99 | -9.7625E-02 | 7.5535E-02 | 0 | 0 | 0 | 0 |
| 5 | 5.0113 | -1.437E-01 | 4.1296E-02 | 0 | 0 | 0 | 0 |
| 6 | -3.3182 | -1.9067E-02 | -9.506E-04 | 5.4271E-03 | 0 | 0 | 0 |
| 7 | 31.7087 | -6.6865E-02 | 6.123E-02 | 8.448E-03 | -6.1679E-03 | 0 | 0 |
| 8 | 52.7379 | -1.5716E-01 | 1.1406E-01 | -1.7867E-02 | 2.3502E-02 | 0 | 0 |
| 9 | -61.7984 | -1.1475E-02 | -1.3357E-01 | 1.0543E-01 | -2.6109E-02 | 0 | 0 |
| 10 | 9.2906 | 6.4618E-03 | -1.3405E-01 | 7.643E-02 | -1.3213E-02 | 0 | 0 |
| 11 | -99.0001 | 1.579E-01 | -1.891E-01 | 1.0428E-01 | -4.3243E-02 | 1.1226E-02 | -1.191E-03 |
| 12 | 99 | 8.0634E-02 | -7.6047E-02 | 2.8008E-02 | -6.2353E-03 | 8.2706E-04 | -4.8174E-05 |
| 13 | -4.9236 | -1.3258E-01 | 8.5417E-03 | 1.0372E-02 | -2.8494E-03 | 2.9457E-04 | -1.1184E-05 |
| 14 | -3.5192 | -9.1088E-02 | 2.6799E-02 | -5.8978E-03 | 7.6543E-04 | -4.9145E-05 | 1.181E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.94 | mm | 0.0531 | printed | Example 10 in text.md |
| f_element1 | focal length of element 1 in air |  | -24.34 | mm | 0.195 | printed | Example 10 in text.md |
| f_element6 | focal length of element 6 in air |  | -168.24 | mm | 1.56 | printed | Example 10 in text.md |
| f_element2 | focal length of element 2 in air |  | 2.86 | mm | 0.0229 | printed | Example 10 in text.md |
| f_element7 | focal length of element 7 in air |  | -13.56 | mm | 0.108 | printed | Example 10 in text.md |
| f_element3 | focal length of element 3 in air |  | -8.75 | mm | 0.07 | printed | Example 10 in text.md |
| f_element4 | focal length of element 4 in air |  | -409.56 | mm | 3.28 | printed | Example 10 in text.md |
| f_element5 | focal length of element 5 in air |  | 19.57 | mm | 0.157 | printed | Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices with two decimals only. That makes the calculated focal length 1.1 %
  short (3.898 instead of 3.94 mm). With the usual indices of these plastics, 1.546 for 1.55 and
  1.666 for 1.67, it is 3.939 mm. The focal lengths of the elements differ for the same reason.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Focal length: the table gives 3.898 mm and the patent prints 3.94. The indices are printed with
  two decimals only, which explains the difference; real rays focus sharply at the printed image
  plane. The tolerance of the expected value is wide enough for this.
