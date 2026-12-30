# Miniature camera lens, 6 elements, 5.39 mm, f/1.91

- lens: US11668908B2/table-15
- source: US11668908B2
- example: Table 15, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.39
- f_number: 1.91
- half_field_deg: 40.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging system".
It has 6 elements and 12 aspheric surfaces. The focal length is 5.39 mm at f/1.91, with a half field
of 40.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.5565 behind surface 1, as printed in the patent.
- F-number 1.91 (focal length divided by entrance pupil diameter).
- Half field: 40.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.0571 | 0.8325 | 1.55 / 56.1 | element 1, asphere |
| 2 | 11.9867 | 0.1206 | air | asphere |
| 3 | 11.0370 | 0.385 | 1.68 / 19.2 | element 2, asphere |
| 4 | 4.3203 | 0.4518 | air | asphere |
| 5 | -24.8937 | 0.4197 | 1.55 / 56.1 | element 3, asphere |
| 6 | -35.9624 | 0.1427 | air | asphere |
| 7 | -327.6880 | 0.3639 | 1.67 / 20.4 | element 4, asphere |
| 8 | 312.7036 | 0.5622 | air | asphere |
| 9 | 16.0431 | 0.6201 | 1.55 / 56.1 | element 5, asphere |
| 10 | -3.8656 | 1.0468 | air | asphere |
| 11 | -5.2505 | 0.5005 | 1.54 / 55.9 | element 6, asphere |
| 12 | 3.2021 | 0.4784 | air | asphere |
| 13 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 14 | infinity | 0.1459 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -2.4966 | 3.6633E-02 | 1.204E-03 | -6.47E-03 | 1.23E-02 | -1.303E-02 | 8.768E-03 | -3.7E-03 | 9E-04 | -9.9E-05 |
| 2 | 2.4844 | -2.098E-02 | 1.5635E-02 | -8.6E-04 | -1.791E-02 | 3.0732E-02 | -2.789E-02 | 1.4578E-02 | -4.11E-03 | 4.79E-04 |
| 3 | -5.0173 | -3.154E-02 | 3.0769E-02 | -5.49E-03 | -1.795E-02 | 3.5867E-02 | -3.55E-02 | 2.0531E-02 | -6.44E-03 | 8.46E-04 |
| 4 | -7.3099 | -2.64E-03 | 2.2353E-02 | 4.963E-03 | -5.162E-02 | 1.2952E-01 | -1.7817E-01 | 1.4443E-01 | -6.382E-02 | 1.2042E-02 |
| 5 | 14.3793 | -4.84E-02 | -3.295E-02 | 1.364E-01 | -4.1889E-01 | 7.6698E-01 | -8.718E-01 | 6.0037E-01 | -2.2945E-01 | 3.7545E-02 |
| 6 | 22.2224 | -9.419E-02 | 3.0979E-02 | -2.302E-02 | 2.1199E-02 | -2.195E-02 | 8.256E-03 | 2.241E-03 | -2.22E-03 | 4.22E-04 |
| 7 | 50 | -1.2802E-01 | 5.1495E-02 | -2.544E-02 | 4.6269E-02 | -6.577E-02 | 4.4992E-02 | -1.679E-02 | 3.656E-03 | -3.9E-04 |
| 8 | 49.999 | -9.442E-02 | 2.6362E-02 | -1.32E-03 | 6.434E-03 | -1.32E-02 | 9.131E-03 | -3.26E-03 | 6.41E-04 | -5.5E-05 |
| 9 | -36.6538 | -2.063E-02 | -2.299E-02 | 1.6498E-02 | -1.155E-02 | 7.069E-03 | -2.91E-03 | 7.05E-04 | -8.9E-05 | 4.51E-06 |
| 10 | -4.8641 | 4.225E-03 | -1.829E-02 | 6.455E-03 | -1.69E-03 | 6.78E-04 | -2E-04 | 3E-05 | -2.2E-06 | 6.4E-08 |
| 11 | 0.3401 | -6.455E-02 | 1.3646E-02 | 1.183E-03 | -8.1E-04 | 1.38E-04 | -1.2E-05 | 6.51E-07 | -1.8E-08 | 2.2E-10 |
| 12 | -12.0127 | -3.841E-02 | 8.959E-03 | -1.37E-03 | 1.46E-04 | -1.3E-05 | 9.41E-07 | -5.5E-08 | 2.07E-09 | -3.5E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.39 | mm | 0.0873 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.54 / 55.9,
  1.546 for 1.55 / 56.1, 1.667 for 1.67 / 20.4, 1.678 for 1.68 / 19.2 the focal length is 5.388 mm
  and the rays meet; with the printed ones it is 5.312 mm. These finer indices are those of common
  plastics and glasses with the same Abbe number, our choice.
- The patent does not print the F-number and the field directly. They follow from two conditions of
  its Table 19: TTL f / (ImgH EPD) = 2.58 and f tan(half field) = 4.54 mm. The image height is 4.66
  mm.
