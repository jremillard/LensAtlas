# Camera lens, 8 elements, 4 mm, f/1.93

- lens: US11493733B2/example-11
- source: US11493733B2
- example: Example 11, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.04
- f_number: 1.93
- half_field_deg: 35.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD. from the patent "Optical imaging lens assembly".
It has 8 elements and 16 aspheric surfaces. The focal length is 4.04 mm at f/1.93, with a half field
of 35.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.0802 behind surface 2, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.8234 | 0.6684 | 1.55 / 56.1 | element 1, asphere |
| 2 | 10.3269 | 0.1202 | air | asphere |
| 3 | 7.3621 | 0.23 | 1.67 / 20.4 | element 2, asphere |
| 4 | 5.6968 | 0.04 | air | asphere |
| 5 | 5.0067 | 0.23 | 1.67 / 20.4 | element 3, asphere |
| 6 | 3.1652 | 0.2011 | air | asphere |
| 7 | 8.6783 | 0.4254 | 1.55 / 56.1 | element 4, asphere |
| 8 | -10.3601 | 0.1354 | air | asphere |
| 9 | 289.9099 | 0.2492 | 1.67 / 20.4 | element 5, asphere |
| 10 | 9.1444 | 0.1476 | air | asphere |
| 11 | -35.0143 | 0.3073 | 1.67 / 20.4 | element 6, asphere |
| 12 | -33.9758 | 0.1309 | air | asphere |
| 13 | 10.8803 | 0.4824 | 1.55 / 56.1 | element 7, asphere |
| 14 | -1.8716 | 0.3236 | air | asphere |
| 15 | -3.4909 | 0.2907 | 1.54 / 55.7 | element 8, asphere |
| 16 | 1.5974 | 0.2575 | air | asphere |
| 17 | infinity | 0.11 | 1.52 / 64.2 |  |
| 18 | infinity | 0.5103 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.097 | -9.22E-03 | -1.61E-03 | -1.13E-02 | 1.398E-02 | -1.537E-02 | 7.446E-03 | -4.7E-04 | -1.47E-03 | 4.44E-04 |
| 2 | -9.5276 | -6.802E-02 | -7.81E-03 | 1.8093E-01 | -3.9788E-01 | 5.269E-01 | -4.8015E-01 | 2.8706E-01 | -9.989E-02 | 1.5178E-02 |
| 3 | -6.9715 | -6.877E-02 | -6.152E-02 | 3.0348E-01 | -1.8241E-01 | -6.0919E-01 | 1.583E+00 | -1.8014E+00 | 1.0909E+00 | -2.804E-01 |
| 4 | -1.5945 | 1.1719E-01 | -5.4268E-01 | 2.9524E-01 | 3.0636E+00 | -1.156E+01 | 2.1847E+01 | -2.4555E+01 | 1.5624E+01 | -4.2701E+00 |
| 5 | -10.5676 | 1.5221E-01 | -5.6155E-01 | 3.7652E-01 | 1.6866E+00 | -6.2806E+00 | 1.1588E+01 | -1.3401E+01 | 9.2781E+00 | -2.842E+00 |
| 6 | -3.4234 | 7.55E-04 | -1.517E-02 | -5.5678E-01 | 3.2082E+00 | -1.0254E+01 | 2.0493E+01 | -2.5207E+01 | 1.7389E+01 | -5.0803E+00 |
| 7 | 67.7174 | -8.414E-02 | 4.4821E-02 | -7.5973E-01 | 3.6118E+00 | -1.1246E+01 | 2.2262E+01 | -2.7111E+01 | 1.8417E+01 | -5.2379E+00 |
| 8 | 57.1242 | -1.374E-01 | 2.9382E-02 | -3.0494E-01 | 4.5214E-01 | -1.4253E-01 | -5.1236E-01 | 8.7871E-01 | -5.9594E-01 | 1.6338E-01 |
| 9 | -99 | -2.0454E-01 | 9.9659E-02 | 1.0635E-01 | -1.8961E+00 | 5.9034E+00 | -9.555E+00 | 8.7885E+00 | -4.3122E+00 | 8.5671E-01 |
| 10 | 39.4012 | -2.0003E-01 | 1.6143E-01 | 1.6255E-01 | -1.3898E+00 | 3.2128E+00 | -4.0182E+00 | 2.8634E+00 | -1.0994E+00 | 1.778E-01 |
| 11 | 76.2637 | -1.3437E-01 | -1.5542E-01 | 1.2703E+00 | -3.489E+00 | 5.4241E+00 | -5.0946E+00 | 2.8155E+00 | -8.3535E-01 | 1.022E-01 |
| 12 | 98.5017 | -9.727E-02 | -4.1468E-01 | 1.6538E+00 | -3.3116E+00 | 4.0135E+00 | -3.044E+00 | 1.409E+00 | -3.6208E-01 | 3.9422E-02 |
| 13 | 34.0865 | 7.121E-03 | -4.5609E-01 | 1.1655E+00 | -1.7919E+00 | 1.7355E+00 | -1.0884E+00 | 4.2773E-01 | -9.561E-02 | 9.329E-03 |
| 14 | -10.1296 | 2.3807E-02 | -1.118E-01 | 1.5723E-01 | -1.1233E-01 | 3.7172E-02 | -4.3E-04 | -3.34E-03 | 8.86E-04 | -7.4E-05 |
| 15 | -1.0522 | -2.6466E-01 | 2.3526E-01 | -1.7101E-01 | 1.0645E-01 | -4.215E-02 | 9.669E-03 | -1.2E-03 | 6.74E-05 | -7.3E-07 |
| 16 | -12.9506 | -1.4714E-01 | 1.1724E-01 | -7.187E-02 | 3.1221E-02 | -9.43E-03 | 1.908E-03 | -2.5E-04 | 1.83E-05 | -6E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.04 | mm | 0.0616 | printed | Example 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices with two decimals only. That makes the calculated focal length 1.2 %
  short (3.991 instead of 4.04 mm). With the usual indices of these plastics, 1.546 for 1.55 and
  1.666 for 1.67, it is 4.043 mm.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
