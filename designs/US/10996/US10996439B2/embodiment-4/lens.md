# Wide-angle lens, 5 elements, f/1.2

- lens: US10996439B2/embodiment-4
- source: US10996439B2
- example: Embodiment 4, in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.19
- f_number: 1.2
- half_field_deg: 54.55
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Imaging lens assembly". It has
5 elements and 10 aspheric surfaces. The patent prints no focal length; the table gives 2.169 mm,
with a half field of 54.55 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.6124 behind surface 4, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 54.55 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.0178 | 1.0254 | 1.53 / 55.8 | element 1, asphere |
| 2 | -2.325 | 0.1872 | air | asphere |
| 3 | 4.488 | 0.5 | 1.53 / 55.8 | element 2, asphere |
| 4 | 1.4897 | 1.1108 | air | asphere |
| 5 | -163.6047 | 1.2704 | 1.53 / 55.8 | element 3, asphere |
| 6 | -4.092 | 0.1113 | air | asphere |
| 7 | 5.1862 | 2.3778 | 1.53 / 55.8 | element 4, asphere |
| 8 | -2.5638 | 0.03 | air | asphere |
| 9 | 1.7808 | 0.8141 | 1.62 / 23.5 | element 5, asphere |
| 10 | 1.4765 | 1.0924 | air | asphere |
| 11 | infinity | 0.21 | 1.51 / 64.2 |  |
| 12 | infinity | 0.3499 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -12.3472 | 1.0156E-02 | -1.4977E-03 | 1.482E-04 | -8.8274E-06 | 3.0248E-07 | -5.262E-09 | 3.4787E-11 |
| 2 | -19.0583 | 9.7091E-03 | -2.4556E-03 | 4.254E-04 | -4.4346E-05 | 2.6869E-06 | -8.6024E-08 | 1.1185E-09 |
| 3 | 3.4834 | 5.0675E-02 | -1.0399E-01 | 8.5904E-02 | -4.1348E-02 | 1.1657E-02 | -1.7798E-03 | 1.1218E-04 |
| 4 | -0.2546 | -9.8009E-02 | 2.2559E-01 | -5.4619E-01 | 9.2848E-01 | -9.0115E-01 | 4.6089E-01 | -9.507E-02 |
| 5 | -99 | -4.8695E-03 | -1.9755E-02 | 2.5941E-02 | -2.1526E-02 | 1.0056E-02 | -2.2828E-03 | 1.9711E-04 |
| 6 | 2.4926 | -3.5884E-03 | -2.743E-02 | 2.0257E-02 | -1.1456E-02 | 4.3734E-03 | -9.7333E-04 | 9.1202E-05 |
| 7 | -4.1795 | 1.3251E-02 | -1.7221E-02 | 7.7291E-03 | -1.959E-03 | 2.9088E-04 | -2.2677E-05 | 6.8497E-07 |
| 8 | -1.4485 | -1.3452E-02 | 1.5465E-02 | -7.7917E-03 | 2.2246E-03 | -3.6746E-04 | 3.334E-05 | -1.2833E-06 |
| 9 | -0.8164 | -3.2401E-02 | 9.3521E-03 | -7.0611E-03 | 2.0442E-03 | -2.8026E-04 | 1.8974E-05 | -5.1376E-07 |
| 10 | -1.7193 | 9.3496E-03 | -1.3E-02 | 2.126E-03 | -2.3146E-05 | -3.4319E-05 | 4.8825E-06 | -2.1859E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.3499 | mm | 0.043 | printed | last thickness of the lens table in text.md |
| f | focal length |  | 2.19 | mm | 0.026 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices with two decimals only. That makes the calculated focal length 1.0 %
  short (2.169 instead of 2.19 mm).
- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 2.169 mm follows from the table.
