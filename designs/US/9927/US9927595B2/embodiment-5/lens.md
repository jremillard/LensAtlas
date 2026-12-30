# Miniature camera lens, 5 elements, 2.594 mm, f/2.2

- lens: US9927595B2/embodiment-5
- source: US9927595B2
- example: Embodiment 5, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.594
- f_number: 2.2
- half_field_deg: 40.95
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by SINTAI OPTICAL (SHENZHEN) CO., LTD. from the patent "Lens assembly". It
has 5 elements and 10 aspheric surfaces. The focal length is 2.594 mm at f/2.2, with a half field of
40.95 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.95 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.626 | 0.3477 | 1.544 / 56.1 | element 1, asphere |
| 2 | -3.994 | 0.02 | air | asphere |
| 3 | infinity | 0.02 | air | stop |
| 4 | 3.1058 | 0.2 | 1.636 / 23.9 | element 2, asphere |
| 5 | 1.1588 | 0.2669 | air | asphere |
| 6 | 6.4798 | 0.3011 | 1.544 / 56.1 | element 3, asphere |
| 7 | -8.6534 | 0.4151 | air | asphere |
| 8 | -2.606 | 0.4632 | 1.544 / 56.1 | element 4, asphere |
| 9 | -0.7281 | 0.2598 | air | asphere |
| 10 | 24.6712 | 0.2771 | 1.582 / 30.2 | element 5, asphere |
| 11 | 0.8041 | 0.3785 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.2405 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.59438 | -2.4484E-02 | -9.2674E-02 | 2.5178E-01 | -1.2129E-01 | -1.423E+00 | 9.5055E-01 | 6.2292E-01 |
| 2 | -10.733 | 1.2247E-01 | 4.9333E-02 | -7.448E-01 | 3.6744E-01 | 0 | 0 | 0 |
| 4 | -69.812 | 3.0512E-02 | 7.0926E-01 | -2.6557E+00 | 2.6078E+00 | -3.6613E-01 | 0 | 0 |
| 5 | -7.0797 | 3.5603E-02 | 5.8922E-01 | -1.5388E+00 | 6.1206E-01 | 2.0862E+00 | -3.0173E+00 | 1.1085E+00 |
| 6 | -69.861 | -1.6305E-01 | 1.5945E-01 | -5.8372E-02 | 3.0528E-01 | 7.0426E-01 | -7.377E-01 | -1.2436E-01 |
| 7 | 10.024 | -1.4375E-01 | 1.9752E-02 | -2.0088E-01 | 2.4773E-01 | 5.1998E-01 | -7.0942E-01 | 8.544E-01 |
| 8 | 0 | 1.2159E-02 | -4.0585E-03 | 8.4626E-02 | -1.9031E-01 | -7.0072E-03 | 9.7479E-02 | -2.1318E-02 |
| 9 | -3.7007 | -1.8714E-01 | 3.4047E-01 | -1.853E-01 | 7.3434E-03 | 2.9942E-02 | -2.9071E-03 | -4.6799E-03 |
| 10 | 63.334 | -1.4783E-01 | 4.1422E-02 | 3.359E-03 | -1.7533E-03 | -8.4807E-05 | 1.0408E-04 | -2.4697E-05 |
| 11 | -6.3354 | -1.2611E-01 | 5.6202E-02 | -2.0779E-02 | 3.5712E-03 | -1.7621E-04 | -7.4918E-06 | -6.3471E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.594 | mm | 0.0104 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The aspheric table was read again from the text of the patent in the second check: values of
  surfaces 1, 5, 6, 7, 8, 9, 10 and 11 were missing or had been read wrongly.
