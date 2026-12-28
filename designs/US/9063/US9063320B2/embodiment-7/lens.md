# Miniature camera lens, 6 elements, 7.55 mm, f/1.69

- lens: US9063320B2/embodiment-7
- source: US9063320B2
- example: Embodiment 7, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.55
- f_number: 1.69
- half_field_deg: 32.55
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Photographic lens and
photographic apparatus using the same". It has 6 elements and 11 aspheric surfaces. The focal length
is 7.55 mm at f/1.69, with a half field of 32.55 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.55 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 3.39 | 1.332 | 1.627 / 63.3 | element 1, asphere |
| 3 | 21.252 | 0.11 | air | asphere |
| 4 | infinity | 0.17 | air | stop |
| 5 | 6.805 | 0.58 | 1.651 / 21.54 | element 2, asphere |
| 6 | 3.5 | 0.428 | air | asphere |
| 7 | -94.674 | 0.55 | 1.544 / 56.11 | element 3 |
| 8 | 27.562 | 0.084 | air | asphere |
| 9 | 8.344 | 0.99 | 1.544 / 56.11 | element 4, asphere |
| 10 | 48.879 | 0.619 | air | asphere |
| 11 | -14.741 | 1.469 | 1.544 / 56.11 | element 5, asphere |
| 12 | -2.079 | 0.164 | air | asphere |
| 13 | -11.766 | 0.9 | 1.544 / 56.11 | element 6, asphere |
| 14 | 2.346 | 0.431 | air | asphere |
| 15 | infinity | 0.3 | 1.517 / 64.2 |  |
| 16 | infinity | 0.3 | air |  |
| 17 | infinity | 0.5 | 1.517 / 64.2 |  |
| 18 | infinity | 0.528 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | 1.5892E-04 | -2.3734E-05 | 4.0818E-05 | -1.5847E-06 | 0 | 0 |
| 3 | 0 | -7.8092E-03 | 3.3398E-03 | -5.4882E-04 | 3.1744E-05 | 0 | 0 |
| 5 | 0 | -2.6316E-02 | 9.4402E-03 | -1.8123E-03 | 1.3035E-04 | 0 | 0 |
| 6 | 0 | -2.2933E-02 | 8.4821E-03 | -1.7452E-03 | 1.618E-04 | 0 | 0 |
| 8 | 0 | -1.5802E-03 | 5.3818E-04 | 1.0904E-04 | 7.8264E-06 | 0 | 0 |
| 9 | 0 | -1.2824E-02 | 2.6316E-04 | 1.9175E-04 | -3.2604E-05 | 0 | 0 |
| 10 | 0 | -6.8583E-03 | -1.6274E-03 | 1.2149E-04 | -2.5329E-05 | 0 | 0 |
| 11 | 0 | 1.228E-04 | -9.7444E-04 | -4.0222E-04 | 7.8132E-05 | -1.075E-05 | 0 |
| 12 | -5.7072 | -6.7691E-03 | 1.6068E-03 | -3.2419E-04 | 3.4106E-05 | -1.2459E-06 | 0 |
| 13 | -81.535 | -1.6052E-02 | 1.0126E-03 | 3.5748E-05 | -3.6216E-06 | 5.6915E-08 | 0 |
| 14 | -9.6281 | -1.1253E-02 | 1.1546E-03 | -1.1143E-04 | 6.1676E-06 | -2.1334E-07 | 4.037E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.55 | mm | 0.0302 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  distance to the image.
