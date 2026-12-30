# Miniature camera lens, 5 elements, 4.28 mm, f/2.88

- lens: US8369029B2/example-8
- source: US8369029B2
- example: Example 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.28
- f_number: 2.88
- half_field_deg: 32.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 4.28 mm at f/2.88, with a
half field of 32.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2.88 (focal length divided by entrance pupil diameter).
- Half field: 32.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.114 | air | stop |
| 2 | 2.046520 | 0.725 | 1.544 / 55.9 | element 1, asphere |
| 3 | -7.455006 | 0.282 | air | asphere |
| 4 | -9.950006 | 0.579 | 1.634 / 23.8 | element 2, asphere |
| 5 | 5.603143 | 0.505 | air | asphere |
| 6 | -12.307808 | 0.28 | 1.634 / 23.8 | element 3, asphere |
| 7 | -18.895367 | 0.157 | air | asphere |
| 8 | -2.865453 | 0.559 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.029227 | 0.351 | air | asphere |
| 10 | -4.709997 | 0.586 | 1.530 / 55.8 | element 5, asphere |
| 11 | 1.723928 | 0.7 | air | asphere |
| 12 | infinity | 0.3 | 1.516 / 64.1 | filter or cover glass |
| 13 | infinity | 0.349 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -16.4227 | 1.91584E-01 | -2.34673E-01 | 1.88246E-01 | -1.77754E-01 | 2.63695E-01 | -2.18328E-01 |
| 3 | -2 | -2.32165E-02 | 3.43574E-02 | -2.43391E-01 | 3.8967E-01 | -2.01824E-01 | -5.61745E-02 |
| 4 | 18.7618 | 2.91488E-02 | -8.66789E-02 | 3.12916E-01 | -8.91055E-01 | 1.274E+00 | -6.78225E-01 |
| 5 | 24.4719 | 2.56688E-02 | -6.44951E-02 | 1.2541E-01 | -3.2376E-01 | 3.76869E-01 | -1.6067E-01 |
| 6 | -31.4936 | -8.81856E-02 | -1.69095E-01 | 3.99047E-01 | -4.54874E-01 | 1.81119E-01 | 0 |
| 7 | -1 | -9.9307E-02 | -1.0118E-01 | 1.26019E-01 | -6.45055E-02 | 1.92577E-02 | 0 |
| 8 | 2.28243 | 2.32026E-02 | 4.15662E-02 | -2.08361E-01 | 3.12178E-01 | -1.69602E-01 | 3.27036E-02 |
| 9 | -4.71673 | -9.27984E-02 | 1.32959E-01 | -1.14528E-01 | 6.69665E-02 | -1.758E-02 | 1.39855E-03 |
| 10 | -67.1341 | -1.55393E-02 | -2.92895E-02 | 1.22422E-02 | -7.75596E-04 | -2.07881E-04 | 2.30582E-05 |
| 11 | -10.77742 | -4.51794E-02 | 1.23446E-02 | -5.69898E-03 | 1.53689E-03 | -2.1161E-04 | 1.13274E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.28 | mm | 0.0171 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
