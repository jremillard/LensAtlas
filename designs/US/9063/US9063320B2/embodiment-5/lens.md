# Miniature camera lens, 6 elements, 7.5 mm, f/1.87

- lens: US9063320B2/embodiment-5
- source: US9063320B2
- example: Embodiment 5, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.5
- f_number: 1.87
- half_field_deg: 32.79
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Photographic lens and
photographic apparatus using the same". It has 6 elements and 12 aspheric surfaces. The focal length
is 7.5 mm at f/1.87, with a half field of 32.79 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.79 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.346 | 1.396 | 1.544 / 56.11 | element 1, asphere |
| 2 | -181.735 | 0.161 | air | stop, asphere |
| 3 | 7.383 | 0.58 | 1.651 / 21.54 | element 2, asphere |
| 4 | 3.267 | 0.793 | air | asphere |
| 5 | 131.746 | 0.568 | 1.544 / 56.11 | element 3, asphere |
| 6 | -20.926 | 0.04 | air | asphere |
| 7 | 9.63 | 0.548 | 1.544 / 56.11 | element 4, asphere |
| 8 | 8.955 | 0.624 | air | asphere |
| 9 | -13.88 | 1.587 | 1.531 / 55.75 | element 5, asphere |
| 10 | -1.715 | 0.232 | air | asphere |
| 11 | -9.603 | 0.9 | 1.544 / 56.11 | element 6, asphere |
| 12 | 2.076 | 0.538 | air | asphere |
| 13 | infinity | 0.3 | 1.517 / 64.2 |  |
| 14 | infinity | 0.3 | air |  |
| 15 | infinity | 0.5 | 1.517 / 64.2 |  |
| 16 | infinity | 0.532 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 7.9045E-04 | 9.0958E-05 | 3.5561E-05 | 2.8531E-06 | 0 | 0 |
| 2 | 0 | -4.0164E-03 | 4.3586E-03 | -1.043E-03 | 7.9637E-05 | 0 | 0 |
| 3 | 0 | -2.331E-02 | 9.3867E-03 | -2.2916E-03 | 1.9297E-04 | 0 | 0 |
| 4 | 0 | -2.3099E-02 | 7.2908E-03 | -1.7619E-03 | 1.7731E-04 | 0 | 0 |
| 5 | 0 | -3.9754E-03 | -1.0856E-03 | 1.2058E-04 | -1.1398E-04 | 0 | 0 |
| 6 | 0 | -1.8281E-03 | -4.3708E-04 | -4.0507E-05 | -6.6603E-05 | 0 | 0 |
| 7 | 0 | -1.2824E-02 | 2.6316E-04 | 1.9175E-04 | -3.2604E-05 | 0 | 0 |
| 8 | 0 | -1.3016E-02 | -4.0466E-04 | -1.0013E-05 | -8.3743E-07 | 0 | 0 |
| 9 | 0 | -2.4335E-03 | 7.575E-05 | -6.4068E-04 | 1.0844E-04 | -1.2481E-05 | 0 |
| 10 | -4.5244 | -1.269E-02 | 2.3371E-03 | -3.8086E-04 | 3.2152E-05 | -6.7759E-07 | 0 |
| 11 | -156.57 | -1.5362E-02 | 9.3412E-04 | 3.4638E-05 | -3.3661E-06 | 5.7801E-08 | 0 |
| 12 | -7.8307 | -1.0542E-02 | 1.1403E-03 | -1.0904E-04 | 6.2237E-06 | -2.0649E-07 | 3.3869E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.5 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  distance to the image.
