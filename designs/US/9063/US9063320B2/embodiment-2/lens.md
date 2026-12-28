# Miniature camera lens, 6 elements, 7.55 mm, f/1.86

- lens: US9063320B2/embodiment-2
- source: US9063320B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.55
- f_number: 1.86
- half_field_deg: 32.66
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Photographic lens and
photographic apparatus using the same". It has 6 elements and 10 aspheric surfaces. The focal length
is 7.55 mm at f/1.86, with a half field of 32.66 degrees.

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
- Half field: 32.66 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.25 | 1.472 | 1.544 / 56.11 | element 1, asphere |
| 2 | 1571.375 | 0.173 | air | stop, asphere |
| 3 | 7.284 | 0.58 | 1.651 / 21.54 | element 2, asphere |
| 4 | 3.311 | 0.543 | air | asphere |
| 5 | -26.067 | 0.55 | 1.531 / 55.75 | element 3 |
| 6 | -17.286 | 0.04 | air |  |
| 7 | 10.276 | 0.657 | 1.531 / 55.75 | element 4, asphere |
| 8 | 17.456 | 0.727 | air | asphere |
| 9 | -8.081 | 1.6 | 1.531 / 55.75 | element 5, asphere |
| 10 | -1.442 | 0.077 | air | asphere |
| 11 | -8.204 | 0.949 | 1.531 / 55.75 | element 6, asphere |
| 12 | 1.757 | 0.6 | air | asphere |
| 13 | infinity | 0.3 | 1.517 / 64.2 |  |
| 14 | infinity | 0.3 | air |  |
| 15 | infinity | 0.5 | 1.517 / 64.2 |  |
| 16 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 5.8742E-04 | 1.8688E-04 | 4.2207E-06 | 6.7137E-06 | 0 | 0 |
| 2 | 0 | -7.6978E-03 | 6.0522E-03 | -1.4329E-03 | 1.1431E-04 | 0 | 0 |
| 3 | 0 | -2.9707E-02 | 1.2506E-02 | -3.0447E-03 | 2.5684E-04 | 0 | 0 |
| 4 | 0 | -2.6824E-02 | 9.2188E-03 | -2.0903E-03 | 2.0186E-04 | 0 | 0 |
| 7 | 0 | -1.2424E-02 | 6.932E-05 | 1.6027E-04 | -2.6072E-05 | 0 | 0 |
| 8 | 0 | -9.165E-03 | -3.1691E-05 | 0 | 0 | 0 | 0 |
| 9 | 0 | -6.0947E-03 | 4.3039E-04 | -6.445E-04 | 1.1453E-04 | -9.7778E-06 | 0 |
| 10 | -4.578 | -1.828E-02 | 3.0519E-03 | -5.1179E-04 | 3.5815E-05 | 2.0824E-07 | 0 |
| 11 | -205.69 | -1.3414E-02 | 7.5877E-04 | 2.3031E-05 | -1.6249E-06 | 6.4337E-09 | 0 |
| 12 | -7.9521 | -9.7786E-03 | 1.0701E-03 | -1.0836E-04 | 6.4484E-06 | -2.2542E-07 | 3.7468E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.55 | mm | 0.0302 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  distance to the image.
