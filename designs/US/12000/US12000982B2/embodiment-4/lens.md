# Miniature camera lens, 5 elements, 2.626 mm, f/2.25

- lens: US12000982B2/embodiment-4
- source: US12000982B2
- example: Embodiment 4, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.626
- f_number: 2.25
- half_field_deg: 44.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Raytech Optical (Changzhou) Co., Ltd. from the patent "Camera optical
lens". It has 5 elements and 10 aspheric surfaces. The focal length is 2.626 mm at f/2.25, with a
half field of 44.5 degrees.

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
- Half field: 44.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.016 | air | stop in the patent, stop |
| 2 | 2.046 | 0.706 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | -7.431 | 0.098 | air | 2 in the patent, asphere |
| 4 | -42.163 | 0.211 | 1.661 / 20.53 | 3 in the patent, element 2, asphere |
| 5 | 4.851 | 0.171 | air | 4 in the patent, asphere |
| 6 | 18.471 | 0.395 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | 18.396 | 0.372 | air | 6 in the patent, asphere |
| 8 | -24.332 | 0.496 | 1.5346 / 55.69 | 7 in the patent, element 4, asphere |
| 9 | -1.352 | 0.127 | air | 8 in the patent, asphere |
| 10 | 0.687 | 0.258 | 1.5346 / 55.69 | 9 in the patent, element 5, asphere |
| 11 | 0.457 | 0.631 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.17 | 11 in the patent |
| 13 | infinity | 0.257 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.91193 | -3.7039E-02 | 4.022E-01 | -7.6702E+00 | 7.9041E+01 | -5.1101E+02 | 2.0661E+03 | -5.0601E+03 |
| 3 | 93.364 | -7.8346E-02 | -1.8299E+00 | 1.9542E+01 | -1.355E+02 | 5.9261E+02 | -1.6313E+03 | 2.7493E+03 |
| 4 | -886.89 | -1.137E-01 | -7.2476E-01 | 4.4519E+00 | -1.6182E+01 | 7.2595E+00 | 1.4383E+02 | -4.8599E+02 |
| 5 | 0.66649 | -5.3902E-02 | -1.808E-01 | 2.8696E+00 | -1.8219E+01 | 6.2609E+01 | -1.3576E+02 | 1.8726E+02 |
| 6 | 124.95 | -3.404E-01 | 1.1121E+00 | -7.1623E+00 | 3.3245E+01 | -1.0351E+02 | 2.0536E+02 | -2.5353E+02 |
| 7 | -194.72 | -3.1728E-01 | 7.4093E-01 | -4.4928E+00 | 1.6986E+01 | -4.067E+01 | 6.1265E+01 | -5.6613E+01 |
| 8 | 173.13 | 2.5104E-01 | -1.7699E+00 | 5.9628E+00 | -1.4054E+01 | 2.1584E+01 | -2.0993E+01 | 1.2349E+01 |
| 9 | -1.5193 | -1.7828E-01 | 8.9742E-01 | -2.6024E+00 | 4.4509E+00 | -4.9847E+00 | 3.7202E+00 | -1.7316E+00 |
| 10 | -4.9809 | -4.3855E-01 | 1.3056E-01 | 9.5757E-02 | -8.5964E-02 | 2.4586E-02 | -1.0552E-03 | -9.4009E-04 |
| 11 | -2.4613 | -3.8674E-01 | 3.6425E-01 | -2.3001E-01 | 9.9093E-02 | -2.8815E-02 | 5.5124E-03 | -6.6142E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 6.8445E+03 | -3.9202E+03 |
| 3 | -2.5936E+03 | 1.0482E+03 |
| 4 | 6.5542E+02 | -3.3674E+02 |
| 5 | -1.5149E+02 | 5.4632E+01 |
| 6 | 1.7607E+02 | -5.0745E+01 |
| 7 | 2.9156E+01 | -6.2872E+00 |
| 8 | -3.9511E+00 | 5.1735E-01 |
| 9 | 4.4539E-01 | -4.7914E-02 |
| 10 | 2.0116E-04 | -1.283E-05 |
| 11 | 4.4951E-05 | -1.3166E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.626 | mm | 0.0105 | printed | TABLE-US-00013 or the text next to it |
| ih | image height of the chief ray, magnitude | 44.5 deg | 2.92 | mm | 0.0584 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
