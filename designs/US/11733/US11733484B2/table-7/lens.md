# Telephoto lens, 6 elements, 3.77 mm, f/1.95

- lens: US11733484B2/table-7
- source: US11733484B2
- example: Table 7, TABLE-US-00007 in text.md
- type: telephoto lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.77
- f_number: 1.95
- half_field_deg: 4
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens assembly
and electronic device". It has 6 elements and 10 aspheric surfaces. The focal length is 3.77 mm at
f/1.95, with a half field of 4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 350 from surface 1.
- Stop: surface 3.
- F-number 1.95 (focal length divided by entrance pupil diameter).
- Half field: 4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2 | 1.52 / 64.2 | element 1 |
| 2 | infinity | 0.6841 | air |  |
| 3 | infinity | -0.3841 | air | stop |
| 4 | 1.4154 | 0.566 | 1.55 / 56.1 | element 2, asphere |
| 5 | 4.8993 | 0.045 | air | asphere |
| 6 | 8.8219 | 0.2 | 1.68 / 19.2 | element 3, asphere |
| 7 | 3.7664 | 0.4126 | air | asphere |
| 8 | 8.1580 | 0.2816 | 1.55 / 56.1 | element 4, asphere |
| 9 | 5.4013 | 0.4318 | air | asphere |
| 10 | 17.3265 | 0.5084 | 1.55 / 56.1 | element 5, asphere |
| 11 | -2.5716 | 0.7395 | air | asphere |
| 12 | 2.3382 | 0.32 | 1.54 / 55.9 | element 6, asphere |
| 13 | 0.9150 | 0.2973 | air | asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 15 | infinity | 0.3877 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 4 | -1.3849 | 5.4228E-02 | 1.6636E-01 | -9.3266E-01 | 3.7082E+00 | -9.2098E+00 | 1.4461E+01 | -1.3975E+01 | 7.6006E+00 | -1.7909E+00 |
| 5 | 10.873 | -2.2531E-01 | 4.4875E-01 | -5.6807E-01 | 9.5977E-01 | -2.0861E+00 | -3.0943E-01 | 7.4408E+00 | -9.1537E+00 | 3.3987E+00 |
| 6 | -81.5382 | -2.4859E-01 | 7.1505E-01 | -8.842E-01 | 7.2958E-01 | -6.8625E-01 | -2.4729E+00 | 9.6024E+00 | -1.0672E+01 | 3.9261E+00 |
| 7 | 7.2373 | -9.443E-02 | 2.5638E-01 | 1.1992E+00 | -8.8389E+00 | 2.8696E+01 | -5.5371E+01 | 6.4754E+01 | -4.1839E+01 | 1.1468E+01 |
| 8 | 49.154 | -3.8943E-01 | 1.4037E+00 | -9.3239E+00 | 4.0179E+01 | -1.1102E+02 | 1.9374E+02 | -2.0663E+02 | 1.2286E+02 | -3.1087E+01 |
| 9 | -17.6612 | -3.4539E-01 | 9.224E-01 | -3.9993E+00 | 1.1874E+01 | -2.3298E+01 | 2.9431E+01 | -2.3013E+01 | 1.0143E+01 | -1.9153E+00 |
| 10 | -0.4938 | -1.4501E-01 | 2.2106E-01 | -4.5677E-01 | 7.211E-01 | -7.5099E-01 | 4.9007E-01 | -1.9783E-01 | 4.6141E-02 | -4.78E-03 |
| 11 | -11.4695 | -2.1448E-01 | 3.2068E-01 | -4.7337E-01 | 5.8182E-01 | -4.5231E-01 | 2.1319E-01 | -5.984E-02 | 9.261E-03 | -6.1E-04 |
| 12 | -45.2005 | -6.4016E-01 | 6.0614E-01 | -3.4471E-01 | 1.3258E-01 | -3.455E-02 | 5.975E-03 | -6.6E-04 | 4.14E-05 | -1.1E-06 |
| 13 | -7.4547 | -2.8271E-01 | 2.3768E-01 | -1.2844E-01 | 4.6572E-02 | -1.146E-02 | 1.873E-03 | -1.9E-04 | 1.13E-05 | -2.9E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.77 | mm | 0.0615 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.54 / 55.9,
  1.546 for 1.55 / 56.1, 1.678 for 1.68 / 19.2 the focal length is 3.765 mm and the rays meet; with
  the printed ones it is 3.716 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, none, 3, 4,
  5, 6, 7, 8, 9, 10, 11, 12, 17, 18.
