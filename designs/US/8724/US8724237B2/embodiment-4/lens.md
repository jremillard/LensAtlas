# Miniature camera lens, 6 elements, 3.79 mm, f/2

- lens: US8724237B2/embodiment-4
- source: US8724237B2
- example: Embodiment 4, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.79
- f_number: 2
- half_field_deg: 36
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical photographing lens
system". It has 6 elements and 12 aspheric surfaces. The focal length is 3.79 mm at f/2, with a half
field of 36 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.172 | air | stop |
| 2 | 1.972 | 0.412 | 1.544 / 55.9 | element 1, asphere |
| 3 | 3.063 | 0.074 | air | asphere |
| 4 | 4.097 | 0.53 | 1.544 / 55.9 | element 2, asphere |
| 5 | -4.68 | 0.04 | air | asphere |
| 6 | 65.939 | 0.235 | 1.65 / 21.4 | element 3, asphere |
| 7 | 3.229 | 0.403 | air | asphere |
| 8 | 2.661 | 0.323 | 1.65 / 21.4 | element 4, asphere |
| 9 | 2.449 | 0.345 | air | asphere |
| 10 | 23.186 | 0.876 | 1.535 / 56.3 | element 5, asphere |
| 11 | -1.084 | 0.167 | air | asphere |
| 12 | -5.548 | 0.495 | 1.535 / 56.3 | element 6, asphere |
| 13 | 1.125 | 0.6 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.0401 | -1.8366E-02 | -4.1218E-02 | 8.2916E-02 | -1.5856E-01 | 1.078E-01 | -2.4996E-02 | 0 |
| 3 | -8.027 | -1.3925E-01 | -6.1657E-02 | 6.6996E-02 | 1.5204E-01 | -1.5395E-01 | 3.4867E-02 | 0 |
| 4 | -11.237 | -1.3286E-01 | -8.229E-02 | 2.0653E-01 | 7.1115E-02 | -1.4642E-01 | 3.6653E-02 | 0 |
| 5 | -30 | 1.6257E-02 | -3.2143E-01 | 7.0755E-01 | -8.055E-01 | 4.8244E-01 | -1.1889E-01 | 0 |
| 6 | -21.75 | 3.3754E-02 | -2.1823E-01 | 2.813E-01 | -2.5569E-01 | 1.5672E-01 | -3.9538E-02 | 0 |
| 7 | 1.527 | -7.784E-02 | 1.305E-01 | -3.5414E-01 | 4.3857E-01 | -2.5883E-01 | 6.2218E-02 | 0 |
| 8 | -12.631 | -1.1216E-01 | 5.4239E-02 | 2.3514E-03 | -7.9048E-02 | 5.9349E-02 | -1.4913E-02 | 0 |
| 9 | -19.224 | -5.7216E-02 | -5.6625E-02 | 1.0206E-01 | -9.2487E-02 | 3.8074E-02 | -5.636E-03 | 2.8586E-04 |
| 10 | -6.3092 | -3.0278E-02 | -2.3476E-02 | -5.454E-02 | 1.0642E-01 | -6.8881E-02 | 1.9396E-02 | -1.9341E-03 |
| 11 | -5.384 | -5.2444E-02 | 1.3855E-02 | -7.0565E-02 | 9.8631E-02 | -5.1532E-02 | 1.1855E-02 | -1.0028E-03 |
| 12 | 3 | 1.8158E-02 | -2.663E-01 | 3.0525E-01 | -1.6395E-01 | 4.7247E-02 | -7.0031E-03 | 4.2034E-04 |
| 13 | -5.7432 | -8.9203E-02 | 3.4362E-02 | -7.1731E-03 | 5.1871E-04 | 4.4563E-05 | -9.6562E-06 | 4.7213E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.79 | mm | 0.0152 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
