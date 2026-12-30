# Miniature camera lens, 6 elements, 5.41 mm, f/1.93

- lens: US11668908B2/table-3
- source: US11668908B2
- example: Table 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.41
- f_number: 1.93
- half_field_deg: 40.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging system".
It has 6 elements and 12 aspheric surfaces. The focal length is 5.41 mm at f/1.93, with a half field
of 40.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.5077 behind surface 1, as printed in the patent.
- F-number 1.93 (focal length divided by entrance pupil diameter).
- Half field: 40.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.1297 | 0.8542 | 1.55 / 56.1 | element 1, asphere |
| 2 | 81.1764 | 0.05 | air | asphere |
| 3 | -20.6768 | 0.4461 | 1.63 / 23.3 | element 2, asphere |
| 4 | 7.6269 | 0.4547 | air | asphere |
| 5 | -46.6814 | 0.4285 | 1.55 / 56.1 | element 3, asphere |
| 6 | -22.5761 | 0.2052 | air | asphere |
| 7 | 27.2051 | 0.33 | 1.68 / 19.0 | element 4, asphere |
| 8 | 13.6344 | 0.5142 | air | asphere |
| 9 | 9.4766 | 0.5348 | 1.55 / 56.1 | element 5, asphere |
| 10 | -4.8484 | 1.0536 | air | asphere |
| 11 | -4.4998 | 0.5577 | 1.54 / 55.9 | element 6, asphere |
| 12 | 3.0131 | 0.4617 | air | asphere |
| 13 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 14 | infinity | 0.1297 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -2.6301 | 3.5453E-02 | -1.3E-04 | -6.49E-03 | 2.0796E-02 | -3.159E-02 | 2.8333E-02 | -1.508E-02 | 4.408E-03 | -5.5E-04 |
| 2 | 50 | -2.719E-02 | 3.2948E-02 | 9.079E-03 | -9.636E-02 | 1.7533E-01 | -1.7182E-01 | 9.5489E-02 | -2.784E-02 | 3.257E-03 |
| 3 | -99 | -3.23E-02 | 5.0263E-02 | -2.893E-02 | -1.413E-02 | 5.4051E-02 | -5.917E-02 | 3.3332E-02 | -9.15E-03 | 9.07E-04 |
| 4 | -26.3114 | -5.27E-03 | 2.4306E-02 | -1.122E-02 | -3.928E-02 | 1.3303E-01 | -1.9547E-01 | 1.598E-01 | -6.953E-02 | 1.273E-02 |
| 5 | 50 | -6.773E-02 | -2.344E-02 | 9.8604E-02 | -3.0153E-01 | 5.2428E-01 | -5.6696E-01 | 3.7423E-01 | -1.3788E-01 | 2.1881E-02 |
| 6 | 50 | -1.0884E-01 | 7.6607E-02 | -1.1317E-01 | 1.2859E-01 | -1.2505E-01 | 8.559E-02 | -3.619E-02 | 8.427E-03 | -8.3E-04 |
| 7 | 50 | -1.5001E-01 | 1.4095E-01 | -1.4136E-01 | 1.4907E-01 | -1.5155E-01 | 1.0763E-01 | -4.723E-02 | 1.1626E-02 | -1.23E-03 |
| 8 | -9.5235 | -1.3385E-01 | 1.0997E-01 | -9.362E-02 | 8.3689E-02 | -6.697E-02 | 3.7231E-02 | -1.286E-02 | 2.501E-03 | -2.1E-04 |
| 9 | -67.424 | -3.827E-02 | -1.066E-02 | 1.9023E-02 | -1.719E-02 | 9.611E-03 | -3.42E-03 | 7.23E-04 | -8E-05 | 3.53E-06 |
| 10 | -7.6704 | -1.15E-02 | -1.149E-02 | 1.1349E-02 | -6.93E-03 | 2.801E-03 | -6.7E-04 | 8.96E-05 | -6.3E-06 | 1.76E-07 |
| 11 | 0.0475 | -1.1694E-01 | 6.9688E-02 | -2.789E-02 | 7.698E-03 | -1.37E-03 | 1.55E-04 | -1.1E-05 | 4.25E-07 | -7.2E-09 |
| 12 | -20.114 | -5.526E-02 | 2.4946E-02 | -7.77E-03 | 1.639E-03 | -2.4E-04 | 2.29E-05 | -1.4E-06 | 5.09E-08 | -8E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.41 | mm | 0.178 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.544 for 1.54 / 55.9,
  1.545 for 1.55 / 56.1 the focal length is 5.402 mm and the rays meet; with the printed ones it is
  5.245 mm. These finer indices are those of common plastics and glasses with the same Abbe number,
  our choice.
- The patent does not print the F-number and the field directly. They follow from two conditions of
  its Table 19: TTL f / (ImgH EPD) = 2.56 and f tan(half field) = 4.58 mm. The image height is 4.70
  mm.
- The table prints +4.7230E-02 for A16 of surface 7. All other terms alternate in sign, and with the
  minus sign the ray at the edge of the aperture misses by 0.08 mm instead of 0.97 mm. The minus
  sign is used here.
