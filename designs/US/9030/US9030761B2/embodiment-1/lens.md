# Miniature camera lens, 3 elements, 2.91 mm, f/3

- lens: US9030761B2/embodiment-1
- source: US9030761B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.91
- f_number: 3
- half_field_deg: 42.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging lens assembly". It
has 3 elements and 6 aspheric surfaces. The focal length is 2.91 mm at f/3, with a half field of
42.6 degrees.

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
- Half field: 42.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.054 | air | stop |
| 2 | 1.805 | 0.437 | 1.607 / 26.6 | element 1, asphere |
| 3 | 3.351 | 0.614 | air | asphere |
| 4 | -1.899 | 0.641 | 1.514 / 56.8 | element 2, asphere |
| 5 | -1.692 | 0.205 | air | asphere |
| 6 | 0.916 | 0.42 | 1.535 / 55.7 | element 3, asphere |
| 7 | 1.014 | 1 | air | asphere |
| 8 | infinity | 0.3 | 1.517 / 64.2 |  |
| 9 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0.1879 | -7.4132E-02 | 1.4339E+00 | -7.6675E+00 | 1.8005E+01 | -1.4389E+01 |
| 3 | -0.0068864 | 1.0594E-01 | -2.4954E-03 | 4.0174E-01 | -1.3885E+00 | 1.1692E+00 |
| 4 | -0.56265 | 6.525E-03 | 4.0087E-01 | -8.064E-01 | 8.8293E-01 | -3.5663E-01 |
| 5 | 0.46592 | -2.6429E-01 | 5.5619E-01 | -5.7479E-01 | 3.7058E-01 | -8.7804E-02 |
| 6 | -4.4868 | 1.4944E-01 | -1.5099E-01 | 5.5919E-02 | -9.1491E-03 | 5.4667E-04 |
| 7 | -1.6414 | -8.1503E-03 | -5.1567E-02 | 2.1324E-02 | -3.2691E-03 | 1.714E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.91 | mm | 0.0116 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.82 | mm | 0.0466 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 14.76 | mm | 0.118 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.12 | mm | 0.057 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
