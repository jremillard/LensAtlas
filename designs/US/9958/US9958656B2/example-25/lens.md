# Wide-angle lens, 19 elements, 6.12 mm, f/2.88

- lens: US9958656B2/example-25
- source: US9958656B2
- example: Example 25, TABLE-US-00025 in text.md
- type: wide-angle lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.12
- f_number: 2.88
- half_field_deg: 61.22
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using
the same". It has 19 elements and 8 aspheric surfaces. The focal length is 6.12 mm at f/2.88, with a
half field of 61.22 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 61.22 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.241 | 2.9 | 1.72916 / 54.68 | element 1 |
| 2 | 26 | 7.5 | air |  |
| 3 | 17.155 | 2.8 | 1.497 / 81.61 | element 2, asphere |
| 4 | 7.51 | 13.77 | air | asphere |
| 5 | 20.853 | 1.5 | 1.497 / 81.61 | element 3, asphere |
| 6 | 12.391 | 5.87 | air | asphere |
| 7 | -44.673 | 1.15 | 1.804 / 46.57 | element 4 |
| 8 | 20.635 | 1.53 | air |  |
| 9 | 27.042 | 3.9 | 1.90366 / 31.32 | element 5 |
| 10 | -210.877 | 16.05 | air |  |
| 11 | 90.19 | 2.22 | 1.61772 / 49.81 | element 6 |
| 12 | -71.803 | 1.13 | air | asphere |
| 13 | 39.213 | 0.76 | 1.7552 / 27.51 | element 7 |
| 14 | 12.162 | 3.47 | 1.6398 / 34.46 | element 8 |
| 15 | 351.293 | 4.31 | air |  |
| 16 | infinity | 1.23 | air | stop |
| 17 | -108.349 | 1.77 | 1.497 / 81.54 | element 9 |
| 18 | -19.724 | 0.5 | air |  |
| 19 | -22.779 | 0.7 | 1.91082 / 35.25 | element 10 |
| 20 | 87.789 | 0.03 | air |  |
| 21 | 35.091 | 2.96 | 1.84666 / 23.78 | element 11 |
| 22 | -18.968 | 0.11 | air |  |
| 23 | -18.568 | 0.7 | 1.90366 / 31.32 | element 12 |
| 24 | 133.287 | 6.06 | air |  |
| 25 | 15.936 | 3.02 | 1.497 / 81.54 | element 13, asphere |
| 26 | -102.98 | 0.15 | air | asphere |
| 27 | 88.806 | 0.71 | 1.83481 / 42.71 | element 14 |
| 28 | 15.238 | 4.52 | 1.497 / 81.61 | element 15 |
| 29 | -34.512 | 0.1 | air |  |
| 30 | 39.392 | 5.36 | 1.43875 / 94.93 | element 16 |
| 31 | -13.791 | 0.1 | air |  |
| 32 | -27.724 | 0.7 | 1.51823 / 58.9 | element 17 |
| 33 | 20.901 | 4.6 | 1.497 / 81.54 | element 18 |
| 34 | -22.763 | 0.3 | air |  |
| 35 | -25.93 | 1 | 1.6935 / 53.18 | element 19 |
| 36 | 166.59 | 15.59 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -0.941 | -3.74147E-05 | -3.37982E-08 | 2.91531E-10 | -4.80009E-13 | 3.03435E-16 |
| 4 | -0.894 | 3.68214E-05 | -1.9259E-07 | -2.10875E-09 | 2.77193E-12 | 7.89439E-15 |
| 5 | -1.49 | -1.79309E-04 | 2.92455E-07 | 2.35867E-09 | -1.03471E-11 | 1.26343E-14 |
| 6 | -6.014 | 8.11374E-05 | -3.19735E-06 | 4.37848E-08 | -2.6001E-10 | 6.69506E-13 |
| 12 | 0 | -3.52582E-06 | -1.35083E-08 | 1.59153E-11 | 1.02882E-13 | 0 |
| 25 | 0 | -3.66163E-05 | 7.44649E-07 | 1.12731E-09 | 9.37459E-11 | 0 |
| 26 | 0 | 6.02042E-05 | 1.04226E-06 | 3.77046E-09 | 1.51335E-10 | 0 |
| 36 | 0 | 8.1658E-05 | 2.8549E-07 | -2.35708E-09 | 6.5344E-11 | -4.18521E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.12 | mm | 0.0245 | printed | TABLE-US-00025 or the text next to it |
| ih | image height of the chief ray, magnitude | 61.22 deg | 10.07 | mm | 0.201 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: thicknesses.
