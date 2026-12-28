# Miniature camera lens, 6 elements, 4.087 mm, f/2.05

- lens: US9383546B2/example-2
- source: US9383546B2
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.087
- f_number: 2.05
- half_field_deg: 37.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 6 elements and 12 aspheric surfaces. The focal length is
4.087 mm at f/2.05, with a half field of 37.3 degrees.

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
- Half field: 37.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.125 | air | stop |
| 2 | 1.66101 | 0.631 | 1.54488 / 54.87 | element 1, asphere |
| 3 | 20.85597 | 0.048 | air | asphere |
| 4 | 8.15521 | 0.257 | 1.6335 / 23.62 | element 2, asphere |
| 5 | 2.89873 | 0.461 | air | asphere |
| 6 | -25.01665 | 0.409 | 1.54488 / 54.87 | element 3, asphere |
| 7 | -42.24914 | 0.342 | air | asphere |
| 8 | -12.09693 | 0.425 | 1.54488 / 54.87 | element 4, asphere |
| 9 | -1.36259 | 0.097 | air | asphere |
| 10 | -1.88184 | 0.3 | 1.6335 / 23.62 | element 5, asphere |
| 11 | -2.05011 | 0.393 | air | asphere |
| 12 | -13.36489 | 0.268 | 1.54488 / 54.87 | element 6, asphere |
| 13 | 1.48813 | 0.4 | air | asphere |
| 14 | infinity | 0.21 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.553 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.2338716 | -8.6042175E-02 | 2.5434089E-01 | 2.2812161E-02 | -1.8462846E+00 | 4.682377E+00 | -7.1526235E+00 | 8.8378816E+00 |
| 3 | 350.4796 | -2.1992015E-01 | -2.7025268E-01 | -5.7084382E-02 | 6.8008143E+00 | -1.7676483E+01 | 1.7935425E+01 | -6.5459003E+00 |
| 4 | -7.1784604 | -3.2068263E-01 | -6.8220154E-03 | 3.6078701E-01 | 2.8061966E+00 | -7.0070068E+00 | 7.6703984E+00 | -9.2442099E+00 |
| 5 | -8.4556979 | -1.2908429E-01 | 2.3009944E-01 | 2.5130241E-01 | -6.6217273E-01 | 1.0621253E+00 | -1.3385008E+00 | 1.8317722E-01 |
| 6 | -313.93107 | -2.4280914E-01 | 3.5125377E-01 | -1.0720502E+00 | 1.5159477E+00 | 1.8629037E-01 | -2.4737942E+00 | 3.5681738E-01 |
| 7 | -1349.1659 | -3.3606746E-01 | 6.2008778E-01 | -6.8126308E-01 | -8.2298062E-01 | 1.5527842E+00 | 1.3116883E+00 | -3.1258103E+00 |
| 8 | -1255.2576 | -1.9868231E-01 | 1.9262524E-01 | 8.7748862E-01 | -4.135014E+00 | 7.806692E+00 | -7.264595E+00 | 2.1346591E+00 |
| 9 | -0.56159995 | -1.1706827E-01 | 1.3030589E+00 | -2.8503711E+00 | 2.4756929E+00 | 9.7825656E-01 | -3.68292E+00 | 3.7696632E+00 |
| 10 | -3.9475511 | -2.0039034E-02 | 1.9840687E-01 | -6.8811884E-02 | -2.1223842E-01 | 1.4790917E-01 | 4.5523684E-02 | -4.8285484E-02 |
| 11 | -1.051118757 | 1.239201E-01 | -2.7024297E-02 | -4.6800697E-02 | -8.6293565E-03 | 2.7051192E-02 | 1.1377436E-02 | -1.1701394E-02 |
| 12 | -18.22162 | -2.0670361E-01 | 7.9547928E-02 | 3.6639688E-02 | -1.0064857E-02 | -8.0593994E-03 | 4.4443501E-03 | -9.3304218E-04 |
| 13 | -6.5947143 | -2.2347765E-01 | 1.9377807E-01 | -6.3462838E-02 | 3.7428324E-03 | 3.5142267E-04 | 1.2482486E-03 | -2.0721936E-04 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|
| 2 | -5.6155835E+00 | -4.9673508E+00 | 1.0050155E+01 | -2.2666528E+00 | -3.9030684E+00 | 1.9340861E+00 |
| 3 | 2.8901971E+00 | -1.0476404E+01 | 1.1971041E+01 | -4.9925901E+00 | 3.6592278E-01 | 1.6190682E-01 |
| 4 | 9.061971E+00 | 5.5115828E-02 | -2.7799715E+00 | -8.1671565E+00 | 1.1428241E+01 | -3.8912073E+00 |
| 5 | 2.3070305E+00 | -3.1423121E+00 | 1.0280528E+00 | 1.1133517E+00 | -1.1121679E+00 | 2.9585786E-01 |
| 6 | 2.9802636E+00 | -9.1636868E-01 | -8.567225E-01 | -1.75986E+00 | 2.5241352E+00 | -7.7915438E-01 |
| 7 | -6.5537236E-01 | 3.3910784E+00 | -5.0055115E-01 | -1.9404442E+00 | 1.1382787E+00 | -1.6797603E-01 |
| 8 | 7.6181205E-01 | 1.1634197E+00 | -3.3031204E+00 | 2.9872869E+00 | -1.4176751E+00 | 2.8931819E-01 |
| 9 | -4.5134458E+00 | 4.5015137E+00 | -1.152014E+00 | -1.5621108E+00 | 1.221042E+00 | -2.5524957E-01 |
| 10 | 2.2146451E-03 | -8.6556122E-03 | 9.3373394E-03 | 1.9688499E-04 | -1.8134031E-03 | 3.7655614E-04 |
| 11 | -2.7816153E-03 | 2.3931648E-03 | 2.2772911E-04 | -1.8948653E-04 | -1.8528046E-05 | 8.4726784E-06 |
| 12 | -4.087258E-04 | 5.0358615E-04 | -2.2751719E-04 | 5.4797696E-05 | -6.5451379E-06 | 2.6462981E-07 |
| 13 | -4.7178755E-04 | 3.6028147E-04 | -1.255416E-04 | 2.3557255E-05 | -2.1473962E-06 | 5.8642864E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.087 | mm | 0.0163 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.091 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
