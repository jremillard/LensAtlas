# Miniature camera lens, 6 elements, 4.65 mm, f/1.85

- lens: US8854745B1/example-2
- source: US8854745B1
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.65
- f_number: 1.85
- half_field_deg: 38.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging lens assembly". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.65 mm at f/1.85, with a half field of
38.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 1.85 (focal length divided by entrance pupil diameter).
- Half field: 38.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.437 | air | stop |
| 2 | 1.792 | 0.734 | 1.544 / 55.9 | element 1, asphere |
| 3 | 14.006 | 0.063 | air | asphere |
| 4 | 14.220 | 0.24 | 1.650 / 21.4 | element 2, asphere |
| 5 | 4.293 | 0.196 | air | asphere |
| 6 | infinity | 0.38 | air |  |
| 7 | 10.936 | 0.278 | 1.583 / 30.2 | element 3, asphere |
| 8 | 26.376 | 0.355 | air | asphere |
| 9 | -1.899 | 0.484 | 1.544 / 55.9 | element 4, asphere |
| 10 | -1.467 | 0.1 | air | asphere |
| 11 | -22.423 | 0.361 | 1.583 / 30.2 | element 5, asphere |
| 12 | 6.037 | 0.1 | air | asphere |
| 13 | 3.335 | 1.343 | 1.535 / 55.7 | element 6, asphere |
| 14 | 2.298 | 0.6 | air | asphere |
| 15 | infinity | 0.145 | 1.517 / 64.2 | filter or cover glass |
| 16 | infinity | 0.36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.74883 | -7.6043E-03 | -4.2764E-02 | 8.2476E-02 | -1.0835E-01 | 6.5428E-02 | -1.8843E-02 | 0 |
| 3 | 30.133 | -1.1992E-01 | 1.7665E-01 | -1.5677E-01 | 6.4553E-02 | -1.0434E-02 | -5.0582E-04 | 0 |
| 4 | -49.139 | -1.6985E-01 | 3.4129E-01 | -3.6239E-01 | 2.4043E-01 | -8.3989E-02 | 1.412E-02 | 0 |
| 5 | -21.14 | -2.302E-02 | 7.3561E-02 | 8.1105E-02 | -2.219E-01 | 1.8443E-01 | -4.4335E-02 | 0 |
| 7 | -48.575 | -1.0018E-01 | -1.5041E-01 | 3.8128E-01 | -6.2876E-01 | 4.7029E-01 | -1.2454E-01 | 2.0256E-03 |
| 8 | -14.38 | -7.8898E-02 | -9.1974E-02 | 2.2695E-01 | -3.1258E-01 | 2.1392E-01 | -6.1652E-02 | 5.4115E-03 |
| 9 | -1.2629 | -6.4678E-02 | 1.0926E-01 | -3.8361E-02 | 5.4138E-03 | -8.086E-04 | -5.2827E-05 | 0 |
| 10 | -1.3152 | -5.9894E-02 | 1.1548E-01 | -1.4913E-01 | 1.3086E-01 | -5.8138E-02 | 1.1964E-02 | -8.7752E-04 |
| 11 | -4.79e-08 | 6.8754E-02 | -8.8793E-02 | 2.8387E-02 | -3.0636E-03 | -2.329E-05 | 1.5446E-05 | 0 |
| 12 | -15.351 | -1.6286E-03 | -3.2805E-02 | 4.1752E-03 | 3.3864E-03 | -1.1517E-03 | 1.3696E-04 | -5.8368E-06 |
| 13 | -47.196 | -4.5073E-02 | -1.5598E-02 | 1.1917E-02 | -2.5235E-03 | 2.3896E-04 | -9.2464E-06 | 5.4335E-08 |
| 14 | -11.097 | -1.3584E-02 | -5.8947E-03 | 3.406E-03 | -7.7376E-04 | 8.962E-05 | -5.2968E-06 | 1.2661E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.65 | mm | 0.0186 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
