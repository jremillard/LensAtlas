# Miniature camera lens, 6 elements, 3.97 mm, f/2

- lens: US8743482B1/embodiment-3
- source: US8743482B1
- example: Embodiment 3, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.97
- f_number: 2
- half_field_deg: 37.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 3.97 mm at f/2, with a
half field of 37.6 degrees.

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
- Half field: 37.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.311 | air | stop |
| 2 | 1.616 | 0.608 | 1.544 / 55.9 | element 1, asphere |
| 3 | -52.389 | 0.057 | air | asphere |
| 4 | -3.655 | 0.24 | 1.634 / 23.8 | element 2, asphere |
| 5 | -65.863 | 0.316 | air | asphere |
| 6 | 4.034 | 0.335 | 1.535 / 55.7 | element 3, asphere |
| 7 | 3.458 | 0.248 | air | asphere |
| 8 | -20.843 | 0.65 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.589 | 0.197 | air | asphere |
| 10 | -0.939 | 0.267 | 1.634 / 23.8 | element 5, asphere |
| 11 | -1.173 | 0.281 | air | asphere |
| 12 | 7.93 | 0.74 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.547 | 0.5 | air | asphere |
| 14 | infinity | 0.145 | 1.517 / 64.2 |  |
| 15 | infinity | 0.334 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.019333 | -4.8609E-03 | 3.3022E-02 | -5.1321E-02 | -5.6756E-03 | 7.8733E-02 | -6.8273E-02 | 0 |
| 3 | -1 | -1.2614E-02 | 3.4892E-02 | -5.2552E-02 | -3.1986E-02 | 2.5038E-02 | -9.319E-04 | 0 |
| 4 | -18.865 | 2.1919E-02 | 7.9002E-02 | -8.2728E-02 | -2.3069E-02 | 7.4589E-02 | -1.2371E-02 | 0 |
| 5 | -20 | 4.8333E-02 | 3.3862E-02 | 5.4998E-02 | -1.7657E-01 | 2.2075E-01 | -6.3339E-02 | 0 |
| 6 | -3.7323 | -2.127E-01 | 1.4567E-02 | 4.3537E-04 | -6.7264E-02 | 3.9137E-02 | 1.6136E-02 | 0 |
| 7 | -5.3894 | -1.5572E-01 | 2.202E-02 | -7.0339E-02 | -3.641E-04 | 2.4575E-02 | -6.7686E-03 | 0 |
| 8 | -1 | -5.5366E-02 | -3.4414E-02 | 2.1423E-02 | -5.3391E-02 | -4.8617E-02 | 7.8295E-02 | -2.1983E-02 |
| 9 | -0.40919 | -7.4569E-02 | 3.5365E-02 | 1.1442E-02 | 1.7502E-03 | -1.1958E-02 | -9.851E-05 | 2.9053E-03 |
| 10 | -1.3319 | 1.054E-01 | -1.3526E-01 | 1.5073E-01 | -5.1895E-02 | -6.5637E-03 | 5.0519E-03 | -6.9434E-04 |
| 11 | -1.3942 | 1.131E-01 | -7.8821E-02 | 2.4065E-02 | 9.905E-03 | -2.5925E-03 | -2.4647E-03 | 7.1244E-04 |
| 12 | -7.3594 | -2.2345E-01 | 7.7592E-02 | -4.1331E-02 | 2.1391E-02 | -5.7446E-03 | 8.2618E-04 | -5.5299E-05 |
| 13 | -7.544 | -7.317E-02 | 2.5817E-02 | -9.3901E-03 | 2.3767E-03 | -3.8408E-04 | 3.363E-05 | -1.1577E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.97 | mm | 0.0159 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
