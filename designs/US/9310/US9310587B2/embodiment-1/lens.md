# Miniature camera lens, 5 elements, 3.39 mm, f/2.2

- lens: US9310587B2/embodiment-1
- source: US9310587B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.39
- f_number: 2.2
- half_field_deg: 39.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, imaging device and mobile terminal". It has 5 elements and 10 aspheric surfaces. The focal
length is 3.39 mm at f/2.2, with a half field of 39.5 degrees.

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
- Half field: 39.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -18.451 | 0.345 | 1.544 / 55.9 | element 1, asphere |
| 2 | -2.223 | -0.018 | air | asphere |
| 3 | infinity | 0.048 | air | stop |
| 4 | 1.822 | 0.342 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.197 | 0.263 | air | asphere |
| 6 | 6.136 | 0.922 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.799 | 0.41 | air | asphere |
| 8 | -0.633 | 0.23 | 1.64 / 23.3 | element 4, asphere |
| 9 | -0.886 | 0.229 | air | asphere |
| 10 | 2.143 | 1 | 1.535 / 55.7 | element 5, asphere |
| 11 | 1.703 | 0.5 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.337 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1 | 2.835E-02 | 4.0263E-02 | -3.8926E-01 | 1.047E+00 | -1.4046E+00 | 9.4956E-01 | -2.58E-01 |
| 2 | -19.595 | -8.2446E-04 | -1.024E-04 | -3.7508E-02 | 2.3354E-01 | -5.5348E-01 | 5.8908E-01 | -2.3913E-01 |
| 4 | -19.989 | 2.6348E-01 | -8.1931E-01 | 1.9088E+00 | -3.4557E+00 | 4.0439E+00 | -2.6931E+00 | 7.4682E-01 |
| 5 | -6.3153 | 5.399E-03 | 6.1102E-03 | -4.5248E-02 | -1.7014E-01 | 3.8664E-01 | -3.4112E-01 | 1.1747E-01 |
| 6 | 4.8729 | -3.1271E-02 | 1.5797E-01 | -5.2676E-01 | 1.1409E+00 | -1.4294E+00 | 8.8882E-01 | -2.082E-01 |
| 7 | -10.152 | -1.8646E-01 | 2.0614E-01 | -2.9576E-01 | 2.9943E-01 | -1.1976E-01 | -4.2624E-02 | 3.2875E-02 |
| 8 | -2.4895 | 1.812E-01 | -6.3288E-01 | 1.224E+00 | -1.2302E+00 | 7.5471E-01 | -2.9772E-01 | 5.5956E-02 |
| 9 | -3.3897 | 5.8411E-02 | -2.0596E-01 | 3.5535E-01 | -2.1118E-01 | 5.5527E-02 | -8.9082E-03 | 1.5824E-03 |
| 10 | -3.2142 | -2.4197E-01 | 1.38E-01 | -8.4015E-02 | 3.8567E-02 | -1.1303E-02 | 1.9258E-03 | -1.3574E-04 |
| 11 | -10.978 | -4.5223E-03 | -2.7277E-02 | 1.6375E-02 | -5.3116E-03 | 9.6916E-04 | -9.4127E-05 | 3.7347E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.39 | mm | 0.0136 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.61 | mm | 0.0369 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.94 | mm | 0.0555 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.67 | mm | 0.0214 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.39 | mm | 0.0431 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -74.77 | mm | 0.598 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
