# Wide-angle lens, 6 elements, 3.097 mm, f/2.15

- lens: US11644648B2/embodiment-1
- source: US11644648B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.097
- f_number: 2.15
- half_field_deg: 45.79
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC OPTICS SOLUTIONS PTE. LTD. from the patent "Camera optical lens including
six lenses of ++−+−+ refractive powers". It has 6 elements and 12 aspheric surfaces. The focal
length is 3.097 mm at f/2.15, with a half field of 45.79 degrees.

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
- Half field: 45.79 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.018 | air | stop in the patent, stop |
| 2 | 3.712 | 0.379 | 1.5445 / 55.99 | 1 in the patent, element 1, asphere |
| 3 | 10.222 | 0.125 | air | 2 in the patent, asphere |
| 4 | -9.983 | 0.365 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | -2.241 | 0.106 | air | 4 in the patent, asphere |
| 6 | 4.12 | 0.234 | 1.6613 / 20.37 | 5 in the patent, element 3, asphere |
| 7 | 2.493 | 0.391 | air | 6 in the patent, asphere |
| 8 | -4.924 | 0.5 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -1.868 | 0.273 | air | 8 in the patent, asphere |
| 10 | -0.818 | 0.331 | 1.6713 / 19.24 | 9 in the patent, element 5, asphere |
| 11 | -1.095 | 0.03 | air | 10 in the patent, asphere |
| 12 | 1.129 | 0.842 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 0.979 | 1.034 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 23.896 | -7.8084E-02 | 2.9369E-01 | -8.5994E+00 | 6.2157E+01 | -2.098E+02 | 3.3661E+02 | -2.0998E+02 |
| 3 | -54.755 | -3.6293E-02 | 1.1424E+00 | -6.1912E+00 | 1.5631E+01 | -1.4266E+01 | -9.9529E+00 | 1.4958E+01 |
| 4 | 19.394 | 3.4788E-02 | 5.4549E-01 | -2.5924E+00 | 5.795E+00 | -6.6739E+00 | 1.6784E+00 | -3.0961E+00 |
| 5 | 1.8049 | -7.3338E-02 | 3.5185E-01 | -9.7817E-01 | 9.6243E-01 | 1.4335E+00 | -4.8549E+00 | 3.1704E+00 |
| 6 | -210.65 | -1.4275E-01 | -1.6943E-01 | -3.4251E-02 | 4.4426E-01 | -2.6207E-01 | -4.1691E-01 | 5.2533E-01 |
| 7 | -34.956 | -1.0439E-01 | -1.1394E-01 | 2.592E-03 | 5.7502E-02 | -2.3726E-02 | -3.1138E-02 | 4.5229E-02 |
| 8 | -10.482 | -8.3304E-02 | 3.3971E-02 | -5.4954E-03 | -3.1472E-02 | 8.0089E-03 | 6.807E-02 | -3.8106E-02 |
| 9 | 1.0801 | -8.7923E-02 | 5.2444E-02 | 1.5304E-02 | 6.3958E-03 | 1.0852E-02 | 3.3831E-03 | -3.9605E-03 |
| 10 | -4.4452 | -8.6893E-03 | -7.6238E-03 | 9.8026E-03 | -2.2086E-03 | -5.2121E-03 | -2.0275E-03 | 7.0424E-04 |
| 11 | -3.2451 | 5.2829E-02 | -1.3273E-02 | -2.6217E-03 | -5.6374E-04 | -7.619E-05 | 4.477E-05 | 7.1174E-05 |
| 12 | -5.4246 | -6.2758E-02 | 5.1585E-03 | 2.816E-04 | 2.5328E-05 | -5.9146E-07 | -2.2363E-06 | -3.5578E-07 |
| 13 | -3.7665 | -3.9305E-02 | 6.8926E-03 | -8.1571E-04 | 3.3333E-05 | 1.3225E-06 | 5.3292E-08 | -2.4027E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.097 | mm | 0.0124 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 45.79 deg | 3.284 | mm | 0.0657 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
