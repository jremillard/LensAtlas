# Wide-angle lens, 6 elements, 3.12 mm, f/2.08

- lens: US9841582B2/example-1
- source: US9841582B2
- example: Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.12
- f_number: 2.08
- half_field_deg: 61
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 6 elements and 7 aspheric surfaces. The focal length is 3.12 mm at f/2.08, with a half field of
61 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 61.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.4734 | 1.5 | 1.755 / 52.32 | element 1 |
| 2 | 4.7938 | 1.9 | air |  |
| 3 | -18.3582 | 0.7766 | 1.53409 / 55.87 | element 2, asphere |
| 4 | 3.2853 | 1.1897 | air | asphere |
| 5 | 8.9279 | 4.5085 | 1.717 / 47.93 | element 3 |
| 6 | -5.0292 | 0.15 | air |  |
| 7 | infinity | 1.0108 | air | stop |
| 8 | 4.9124 | 1.1317 | 1.6336 / 23.61 | element 4, asphere |
| 9 | 1.9494 | 3.3347 | 1.53409 / 55.87 | element 5, asphere |
| 10 | -5.7128 | 0.3176 | air | asphere |
| 11 | -8.6379 | 0.9999 | 1.6336 / 23.61 | element 6, asphere |
| 12 | -254.2142 | 2.9451 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -6.0805849 | 4.8992018E-16 | 2.2186548E-02 | -5.7914687E-02 | 6.0168484E-02 | -3.0602647E-02 | 6.872319E-03 | 3.2189528E-04 |
| 4 | -0.64076248 | 1.2938543E-15 | 4.6115748E-02 | -1.4088254E-01 | 2.1887231E-01 | -1.9301048E-01 | 1.0690938E-01 | -3.3437871E-02 |
| 8 | -2.1540757 | -2.0051297E-17 | -2.0404639E-04 | -3.3988595E-03 | 1.3370773E-02 | -1.6848285E-02 | 9.1078448E-03 | -3.9229415E-04 |
| 9 | -1.48483951 | 0 | 1.1328695E-02 | -4.8246927E-02 | 5.1593916E-02 | 2.6530301E-02 | -7.6449555E-02 | 4.2621704E-02 |
| 10 | 0.637063 | -1.4782273E-15 | -9.6862007E-02 | 2.5876587E-01 | -4.380437E-01 | 4.562978E-01 | -2.4812403E-01 | 2.4097506E-02 |
| 11 | -10.8193444 | 2.0223931E-18 | -7.9869498E-02 | 2.1876672E-02 | 3.4458855E-02 | -1.0294869E-02 | -1.6354867E-02 | 4.6599412E-03 |
| 12 | -11 | -1.4277065E-17 | -1.1737517E-02 | -4.166155E-02 | 2.6109202E-02 | 3.5905134E-02 | -2.8230719E-02 | -1.3335406E-02 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | -5.3353927E-04 | 1.0045497E-04 | 1.9444374E-06 | -3.354487E-06 | 4.2403921E-07 | 1.4163425E-08 | -8.3841672E-09 |
| 4 | 4.6858839E-04 | 4.4489595E-03 | -1.6248931E-03 | 7.1766534E-05 | 8.9422542E-05 | -2.083144E-05 | 6.510045E-07 |
| 8 | -1.7410523E-03 | 6.1094575E-04 | 5.2676088E-05 | -7.2790532E-05 | 1.0912115E-05 | 2.8558248E-06 | -1.0041659E-06 |
| 9 | 2.0539238E-03 | -1.071242E-02 | 3.6830262E-03 | 2.6224684E-04 | -5.4121569E-04 | 1.1865571E-04 | 2.0999119E-05 |
| 10 | 4.6908885E-02 | -2.2172654E-02 | 5.1170906E-04 | 2.0239326E-03 | -4.8327343E-04 | -7.990651E-06 | 2.36091E-05 |
| 11 | 6.5980632E-03 | -1.3488746E-03 | -1.7522256E-03 | 2.4344545E-04 | 2.8980583E-04 | -2.6964951E-05 | -2.9010523E-05 |
| 12 | 1.4157899E-02 | 2.7557838E-03 | -4.0104542E-03 | -3.2603078E-04 | 6.9406726E-04 | 2.0515258E-05 | -7.3022736E-05 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | 6.0674665E-10 | 3.0858192E-11 | -5.9852211E-12 | 2.1570408E-13 |
| 4 | 3.7113447E-07 | -7.8298262E-08 | 9.5908922E-09 | -5.6167875E-10 |
| 8 | 3.622848E-09 | 2.7616935E-08 | -1.733426E-09 | -1.5621942E-10 |
| 9 | -1.1359594E-05 | 5.0731479E-07 | 3.0678491E-07 | -3.615509E-08 |
| 10 | -5.141612E-06 | 1.230759E-07 | 1.4459396E-07 | -1.7770446E-08 |
| 11 | 1.6704429E-06 | 1.6133017E-06 | -4.4067564E-08 | -3.8285075E-08 |
| 12 | -5.232116E-07 | 4.2901853E-06 | -8.6987039E-10 | -1.0778801E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.12 | mm | 0.0125 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
