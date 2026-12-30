# Miniature camera lens, 6 elements, 4.35 mm, f/2.6

- lens: US8379323B2/table-1
- source: US8379323B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.35
- f_number: 2.6
- half_field_deg: 32.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 4.35 mm at f/2.6, with a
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
- F-number 2.6 (focal length divided by entrance pupil diameter).
- Half field: 32.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.215 | air | stop |
| 2 | 1.705590 | 0.51 | 1.543 / 56.5 | element 1, asphere |
| 3 | -16.968700 | 0.084 | air | asphere |
| 4 | 3.743300 | 0.304 | 1.634 / 23.8 | element 2, asphere |
| 5 | 1.591560 | 0.523 | air | asphere |
| 6 | 12.944900 | 0.264 | 1.634 / 23.8 | element 3, asphere |
| 7 | 5.030900 | 0.15 | air | asphere |
| 8 | -11.099500 | 0.62 | 1.544 / 55.9 | element 4, asphere |
| 9 | -2.235890 | 0.2 | air | asphere |
| 10 | -2.283450 | 0.5 | 1.544 / 55.9 | element 5, asphere |
| 11 | -1.225000 | 0.695 | air | asphere |
| 12 | -1.132790 | 0.365 | 1.544 / 55.9 | element 6, asphere |
| 13 | -8.928600 | 0.4 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 | filter or cover glass |
| 15 | infinity | 0.283 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.595086 | 1.9778E-02 | 2.66008E-02 | -2.71006E-02 | 3.03548E-02 | -2.95379E-02 | 5.20952E-03 | 0 |
| 3 | -1 | 1.76094E-02 | 7.02485E-02 | -9.06988E-02 | -7.03179E-02 | 1.19766E-01 | -4.98156E-02 | 0 |
| 4 | -3.40839 | -7.84598E-02 | 1.62294E-01 | -1.92185E-01 | 8.50525E-02 | -1.05664E-01 | 8.44373E-02 | 0 |
| 5 | -1 | -1.0228E-01 | 1.94798E-01 | -1.52184E-01 | 4.04229E-02 | 3.10189E-02 | -5.02264E-04 | 0 |
| 6 | 3 | -2.50966E-01 | 1.31837E-01 | -1.76368E-01 | 1.55123E-01 | -2.52004E-02 | 2.49919E-04 | 0 |
| 7 | -1 | -2.81093E-01 | 1.76878E-01 | -1.33764E-01 | 7.46328E-02 | -6.01139E-03 | -5.36282E-03 | 0 |
| 8 | -1 | -1.05883E-01 | 8.02386E-02 | 6.67582E-03 | -2.09288E-02 | 6.17892E-03 | -4.8916E-04 | 0 |
| 9 | -0.63443 | -1.56333E-02 | 6.23103E-03 | -1.10583E-04 | 1.47629E-03 | 1.04199E-03 | 0 | 0 |
| 10 | 0.0389386 | -7.67629E-03 | -2.1699E-04 | 4.54114E-03 | 8.50047E-04 | 5.64722E-05 | -2.29554E-05 | 0 |
| 11 | -0.736101 | 7.659E-02 | -2.66978E-02 | 3.40343E-02 | -1.12146E-02 | 1.22347E-03 | -1.63845E-05 | 0 |
| 12 | -2.90176 | 7.97879E-02 | -3.90276E-02 | 7.91676E-03 | -6.78177E-04 | 5.06513E-05 | -4.30018E-06 | -6.9806E-08 |
| 13 | -1 | 4.40046E-02 | -2.19589E-02 | 2.65336E-03 | 4.21335E-05 | -2.59321E-05 | -2.13623E-06 | 5.26659E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.35 | mm | 0.0174 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Terms that a line break had cut in the text of the patent were added.
