# Miniature camera lens, 7 elements, 6.24 mm, f/1.87

- lens: US11543634B2/example-4
- source: US11543634B2
- example: Example 4, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.24
- f_number: 1.87
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
group". It has 7 elements and 14 aspheric surfaces. The focal length is 6.24 mm at f/1.87.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.8819 behind surface 1, as printed in the patent.
- F-number 1.87 (focal length divided by entrance pupil diameter).
- Field: image heights up to 2.75.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.8762 | 1.2498 | 1.55 / 56.1 | element 1, asphere |
| 2 | -11.4679 | 0.03 | air | asphere |
| 3 | -142.4094 | 0.24 | 1.67 / 20.4 | element 2, asphere |
| 4 | 2.6357 | 0.056 | air | asphere |
| 5 | 2.1265 | 0.2632 | 1.65 / 23.5 | element 3, asphere |
| 6 | 2.6900 | 0.3942 | air | asphere |
| 7 | 14.4242 | 0.24 | 1.55 / 56.1 | element 4, asphere |
| 8 | 4.3250 | 0.4338 | air | asphere |
| 9 | 336.8275 | 0.3599 | 1.67 / 20.4 | element 5, asphere |
| 10 | -12.0188 | 0.6898 | air | asphere |
| 11 | 3.8502 | 0.24 | 1.55 / 56.1 | element 6, asphere |
| 12 | 3.3975 | 0.5364 | air | asphere |
| 13 | -4.0937 | 0.4168 | 1.54 / 55.9 | element 7, asphere |
| 14 | -17690.6535 | 0.392 | air | asphere |
| 15 | infinity | 0.11 | 1.52 / 64.2 | filter or cover glass |
| 16 | infinity | 0.298 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.0063 | -2.1045E-03 | -3.7522E-03 | 7.718E-03 | -1.2185E-02 | 1.137E-02 | -6.6223E-03 | 2.3174E-03 | -4.4937E-04 | 3.6629E-05 |
| 2 | -3.3435 | -2.4088E-02 | 5.1814E-02 | -5.1819E-02 | 3.202E-02 | -9.3934E-03 | -1.0972E-03 | 1.7755E-03 | -5.2062E-04 | 5.3244E-05 |
| 3 | -99 | -4.8841E-02 | 7.5466E-02 | -7.3454E-02 | 3.6149E-02 | 8.183E-03 | -2.1715E-02 | 1.2143E-02 | -3.0699E-03 | 3.0295E-04 |
| 4 | 0.0508 | -1.663E-01 | 1.5801E-01 | -2.5247E-01 | 2.9514E-01 | -1.658E-01 | 6.1045E-03 | 4.0784E-02 | -1.9011E-02 | 2.7659E-03 |
| 5 | 0.0104 | -1.6632E-01 | 1.1735E-01 | -1.8449E-01 | 1.8898E-01 | 6.7658E-02 | -3.224E-01 | 2.8271E-01 | -1.0698E-01 | 1.5309E-02 |
| 6 | -0.9016 | -1.3701E-02 | 6.8219E-02 | -2.2744E-01 | 8.294E-01 | -1.6578E+00 | 2.1607E+00 | -1.8066E+00 | 8.6334E-01 | -1.7568E-01 |
| 7 | -4.0517 | -3.9806E-02 | 8.6112E-02 | 1.085E-01 | -4.2373E-01 | 8.4313E-01 | -9.999E-01 | 6.8326E-01 | -2.4381E-01 | 3.5172E-02 |
| 8 | -1.8689 | -6.7773E-02 | 1.29E-01 | -1.1033E-01 | 2.0224E-01 | -3.4368E-01 | 4.0068E-01 | -2.9127E-01 | 1.0981E-01 | -1.2841E-02 |
| 9 | -99 | -1.1497E-01 | -1.7097E-01 | 1.0581E+00 | -3.8996E+00 | 8.7146E+00 | -1.2175E+01 | 1.0349E+01 | -4.9088E+00 | 9.9443E-01 |
| 10 | 44.7559 | -1.0981E-01 | -5.8515E-03 | 1.5051E-01 | -5.7087E-01 | 1.1299E+00 | -1.3335E+00 | 9.366E-01 | -3.6399E-01 | 6.0581E-02 |
| 11 | -54.3696 | -1.4847E-01 | 6.5487E-02 | -2.383E-01 | 3.9624E-01 | -4.2855E-01 | 2.9708E-01 | -1.2161E-01 | 2.6602E-02 | -2.3949E-03 |
| 12 | -72.2771 | -9.9825E-02 | -5.8877E-02 | 6.2598E-02 | -4.314E-02 | 1.0697E-02 | 9.6518E-03 | -7.3115E-03 | 1.8011E-03 | -1.5576E-04 |
| 13 | 2.1193 | -3.2037E-01 | 4.0394E-01 | -4.0367E-01 | 3.1512E-01 | -1.6774E-01 | 5.7396E-02 | -1.2026E-02 | 1.404E-03 | -7.0027E-05 |
| 14 | 99 | -3.1953E-01 | 3.4689E-01 | -3.1456E-01 | 2.1973E-01 | -1.0642E-01 | 3.3614E-02 | -6.5893E-03 | 7.2746E-04 | -3.449E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.24 | mm | 0.116 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.544 for 1.54 / 55.9,
  1.546 for 1.55 / 56.1, 1.667 for 1.67 / 20.4 the focal length is 6.239 mm and the rays meet; with
  the printed ones it is 6.134 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
