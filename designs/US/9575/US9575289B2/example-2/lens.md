# Miniature camera lens, 5 elements, 4.291 mm, f/2.2

- lens: US9575289B2/example-2
- source: US9575289B2
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.291
- f_number: 2.2
- half_field_deg: 34
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
including the same". It has 5 elements and 10 aspheric surfaces. The focal length is 4.291 mm at
f/2.2, with a half field of 34 degrees.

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
- Half field: 34.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.445 | 0.745 | 1.544 / 55.9 | element 1, asphere |
| 2 | -12.15716 | -0.017 | air | asphere |
| 3 | infinity | 0.096 | air | stop |
| 4 | -9.52867 | 0.139 | 1.634 / 23.8 | element 2, asphere |
| 5 | 3.2377 | 0.549 | air | asphere |
| 6 | 11.93721 | 0.179 | 1.634 / 23.8 | element 3, asphere |
| 7 | 10.81758 | 0.409 | air | asphere |
| 8 | -3.39001 | 0.781 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.11273 | 0.282 | air | asphere |
| 10 | -4.01045 | 0.58 | 1.535 / 56.3 | element 5, asphere |
| 11 | 1.86356 | 0.457 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.403 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -4.80126 | 2.1063101E-01 | -1.6197388E-01 | 1.6608089E-01 | -9.7000722E-02 | 2.3475593E-02 | -1.3026942E-02 | 2.7040941E-03 |
| 2 | -787.3264 | -8.942915E-03 | 3.7967568E-02 | -1.4456253E-01 | 2.9229107E-01 | -3.1855376E-01 | 1.4249499E-01 | -1.4059531E-02 |
| 4 | -164.2325 | 3.198807E-02 | 3.4586715E-02 | 1.8422717E-01 | -6.212181E-01 | 8.3484807E-01 | -3.8784477E-01 | 1.2226571E-02 |
| 5 | -8.606206 | 6.2270148E-02 | 5.1859634E-02 | 1.648998E-01 | -3.0432015E-01 | 2.2550255E-01 | -6.0428287E-02 | 1.4154798E-01 |
| 6 | -868.8414 | -2.6870162E-01 | -1.7773117E-01 | 2.1408084E-01 | -2.5776117E-01 | 1.9905442E-01 | 6.1949683E-03 | -2.8610599E-02 |
| 7 | -581.1773 | -2.1293802E-01 | -9.3380452E-02 | 1.0968293E-01 | -2.4329411E-02 | 3.3999086E-02 | -1.7183898E-03 | -5.8991946E-04 |
| 8 | 4.871018 | -1.0110948E-03 | 3.3114691E-02 | -1.5096235E-01 | 2.0086798E-01 | -1.0433334E-01 | 1.9219898E-02 | 4.4010324E-04 |
| 9 | -4.16121 | -1.3666935E-01 | 1.1554843E-01 | -9.9156376E-02 | 4.7450542E-02 | -8.3384056E-03 | 1.028678E-04 | -2.8108462E-05 |
| 10 | -19.40289 | -6.1478923E-02 | -7.0679986E-03 | 1.0749195E-02 | -1.1183943E-03 | -2.1266964E-04 | 1.5348619E-05 | 3.0090091E-06 |
| 11 | -11.61828 | -6.0337544E-02 | 1.7634257E-02 | -5.8702738E-03 | 1.1799303E-03 | -1.2373131E-04 | 4.5077633E-06 | 1.3882324E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.291 | mm | 0.0172 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.058 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
