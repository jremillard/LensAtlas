# Miniature camera lens, 6 elements, 7.16 mm, f/1.76

- lens: US9274315B2/embodiment-6
- source: US9274315B2
- example: Embodiment 6, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.16
- f_number: 1.76
- half_field_deg: 34.27
- wavelength_um: 0.5461
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Photographing lens and
electronic apparatus including the same". It has 6 elements and 12 aspheric surfaces. The focal
length is 7.16 mm at f/1.76, with a half field of 34.27 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.02 behind surface 3, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.27 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 3.75 | 1.132 | 1.531 / 55.75 | element 1, asphere |
| 3 | 160.038 | 0.04 | air | asphere |
| 4 | infinity | 0.007 | air |  |
| 5 | infinity | 0.04 | air |  |
| 6 | 26.878 | 1 | 1.531 / 55.75 | element 2, asphere |
| 7 | -3053.126 | 0.068 | air | asphere |
| 8 | 39.683 | 0.45 | 1.633 / 23.36 | element 3, asphere |
| 9 | 5.254 | 0.378 | air | asphere |
| 10 | 5.405 | 0.737 | 1.544 / 56.11 | element 4, asphere |
| 11 | 6.329 | 0.542 | air | asphere |
| 12 | -38.312 | 1.838 | 1.544 / 56.11 | element 5, asphere |
| 13 | -1.731 | 0.168 | air | asphere |
| 14 | infinity | 0 | air |  |
| 15 | -18.584 | 1 | 1.544 / 56.11 | element 6, asphere |
| 16 | 1.823 | 0.57 | air | asphere |
| 17 | infinity | 0.5 | 1.517 / 64.2 |  |
| 18 | infinity | 1.09 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | -1.5251E-03 | 2.3529E-05 | -1.5014E-04 | 1.2791E-05 | 5.6189E-07 |
| 3 | 0 | 6.343E-03 | -3.7644E-03 | 7.4794E-04 | -2.6608E-05 | 0 |
| 6 | 0 | 7.5599E-03 | -4.1007E-03 | 7.9779E-04 | 1.9304E-05 | -1.6149E-05 |
| 7 | 1293500 | -9.7499E-03 | -3.6634E-03 | 5.9465E-04 | 1.1285E-06 | -5.5008E-06 |
| 8 | 0 | -4.4689E-03 | -3.6925E-03 | 3.8892E-04 | 3.2468E-05 | 5.0219E-06 |
| 9 | 0 | 6.343E-03 | -2.0212E-03 | 7.6024E-04 | -2.0097E-04 | 2.9263E-05 |
| 10 | 0 | -7.3741E-03 | -4.8415E-04 | 3.7113E-05 | -1.5671E-05 | 0 |
| 11 | 0 | -6.7124E-03 | -5.2755E-04 | -1.7824E-05 | -2.0933E-05 | 0 |
| 12 | 0 | -4.4577E-05 | -2.9062E-03 | 5.831E-04 | -7.006E-05 | 0 |
| 13 | -5.2396 | -3.0458E-02 | 8.7602E-03 | -1.985E-03 | 2.5387E-04 | -1.2538E-05 |
| 15 | 0 | -2.1011E-02 | 2.4645E-03 | -4.8044E-05 | -6.1977E-06 | 2.3056E-07 |
| 16 | -6.8184 | -1.1343E-02 | 1.2755E-03 | -9.131E-05 | 3.1681E-06 | -4.141E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.16 | mm | 0.0286 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
