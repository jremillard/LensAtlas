# Miniature camera lens, 6 elements, 3.354 mm, f/1.8

- lens: US11422342B2/table-1
- source: US11422342B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.354
- f_number: 1.8
- half_field_deg: 42.55
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens
including six lenses of +-+-+—refractive powers". It has 6 elements and 12 aspheric surfaces. The
focal length is 3.354 mm at f/1.8, with a half field of 42.55 degrees.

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
- Half field: 42.545 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.285 | air | stop in the patent, stop |
| 2 | 1.538 | 0.501 | 1.5463 / 55.99 | 1 in the patent, element 1, asphere |
| 3 | 3.173 | 0.086 | air | 2 in the patent, asphere |
| 4 | 2.408 | 0.23 | 1.6672 / 20.41 | 3 in the patent, element 2, asphere |
| 5 | 1.993 | 0.203 | air | 4 in the patent, asphere |
| 6 | 4.927 | 0.319 | 1.5463 / 55.99 | 5 in the patent, element 3, asphere |
| 7 | 12.274 | 0.161 | air | 6 in the patent, asphere |
| 8 | 4.397 | 0.314 | 1.6403 / 23.97 | 7 in the patent, element 4, asphere |
| 9 | 2.957 | 0.133 | air | 8 in the patent, asphere |
| 10 | -7.93 | 0.79 | 1.5463 / 55.99 | 9 in the patent, element 5, asphere |
| 11 | -0.88 | 0.203 | air | 10 in the patent, asphere |
| 12 | -18.432 | 0.42 | 1.537 / 56.12 | 11 in the patent, element 6, asphere |
| 13 | 0.983 | 0.555 | air | 12 in the patent, asphere |
| 14 | infinity | 0.2 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.306 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.46273 | -2.4393E-02 | 5.9971E-02 | -3.2179E-01 | 9.4729E-01 | -1.585E+00 | 1.3492E+00 | -4.684E-01 |
| 3 | -36.037 | -9.9086E-02 | 5.1092E-02 | 6.2306E-01 | -2.4127E+00 | 4.0973E+00 | -3.4117E+00 | 1.0787E+00 |
| 4 | -2.7949 | -3.3419E-01 | 1.7733E-01 | 1.3261E+00 | -4.608E+00 | 7.1907E+00 | -5.5622E+00 | 1.6593E+00 |
| 5 | -2.6814 | -1.6321E-01 | 9.5186E-02 | 7.0039E-01 | -2.0939E+00 | 2.8967E+00 | -2.0381E+00 | 5.7963E-01 |
| 6 | -10.983 | -2.6974E-02 | -2.577E-01 | 7.3633E-01 | -1.2906E+00 | 9.2511E-01 | -5.9094E-01 | 4.4649E-01 |
| 7 | 96.804 | -6.7882E-02 | -7.2186E-01 | 3.3478E+00 | -8.0542E+00 | 1.0453E+01 | -7.2723E+00 | 2.1664E+00 |
| 8 | 7.2921 | -3.3196E-01 | -8.0991E-02 | 6.13E-01 | -8.0606E-01 | 3.7288E-01 | 8.8099E-02 | -9.4498E-02 |
| 9 | -65.85 | 5.6395E-02 | -5.8763E-01 | 1.0825E+00 | -1.2293E+00 | 8.8511E-01 | -3.4616E-01 | 5.4502E-02 |
| 10 | 25.231 | 5.3958E-02 | -4.6238E-02 | -1.662E-01 | 2.7194E-01 | -1.4479E-01 | 3.0537E-02 | -1.8113E-03 |
| 11 | -4.4056 | -2.3988E-01 | 4.0667E-01 | -5.2322E-01 | 4.1614E-01 | -1.7385E-01 | 3.5845E-02 | -2.9106E-03 |
| 12 | 71.003 | -1.545E-01 | 6.9907E-02 | -5.8379E-02 | 3.961E-02 | -1.2684E-02 | 1.8957E-03 | -1.0847E-04 |
| 13 | -6.696 | -1.0549E-01 | 5.3831E-02 | -2.2366E-02 | 5.8723E-03 | -9.0876E-04 | 7.3519E-05 | -2.2825E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.354 | mm | 0.0134 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.545 deg | 3.147 | mm | 0.0629 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- Index: the patent says that the index is at the d line, but 4 of the 5 materials are known glasses
  or plastics that have this index at 555 nm, and 1 fits the d line. So the line named in the patent
  is probably wrong. It is kept here as printed.
