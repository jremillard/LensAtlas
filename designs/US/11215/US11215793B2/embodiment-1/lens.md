# Wide-angle lens, 6 elements, 3.156 mm, f/2.2

- lens: US11215793B2/embodiment-1
- source: US11215793B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.156
- f_number: 2.2
- half_field_deg: 45.59
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It has 6
elements and 12 aspheric surfaces. The focal length is 3.156 mm at f/2.2, with a half field of 45.59
degrees.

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
- Half field: 45.595 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.02 | air | stop in the patent, stop |
| 2 | 2.969 | 0.22 | 1.5445 / 55.99 | 1 in the patent, element 1, asphere |
| 3 | 5.071 | 0.035 | air | 2 in the patent, asphere |
| 4 | 3.831 | 0.359 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | 33.29 | 0.142 | air | 4 in the patent, asphere |
| 6 | 2.069 | 0.23 | 1.6613 / 20.37 | 5 in the patent, element 3, asphere |
| 7 | 2.221 | 0.352 | air | 6 in the patent, asphere |
| 8 | -4.335 | 0.427 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -1.802 | 0.19 | air | 8 in the patent, asphere |
| 10 | -0.774 | 0.337 | 1.6713 / 19.24 | 9 in the patent, element 5, asphere |
| 11 | -1.333 | 0.032 | air | 10 in the patent, asphere |
| 12 | 1.061 | 0.938 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 1.192 | 0.926 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.2147 | -9.6555E-02 | 2.9915E-02 | -2.1254E-01 | -1.9129E-02 | 2.7524E-01 | 3.671E-01 | -8.3048E-01 |
| 3 | -18.398 | 5.7919E-02 | -2.1461E-02 | -6.2269E-01 | -2.0864E-01 | 7.0847E-01 | 1.4427E+00 | -2.3532E+00 |
| 4 | 4.4927 | 1.442E-01 | -3.3576E-02 | -5.2647E-01 | -2.9835E-01 | 6.0641E-01 | 4.8585E-01 | -1.6002E+00 |
| 5 | 0 | -1.5601E-01 | 9.5393E-02 | -2.6159E-01 | 1.4346E-01 | -1.6938E-01 | -4.5196E-01 | 5.2883E-01 |
| 6 | -5.1707 | -1.1597E-01 | -6.8702E-02 | -1.0319E-01 | 6.1844E-02 | 1.3683E-01 | 1.3636E-01 | -1.4963E-01 |
| 7 | 1.4572 | -5.9278E-02 | -1.3617E-01 | -5.3618E-03 | 1.1139E-01 | 1.4578E-02 | -5.7346E-02 | 1.6603E-02 |
| 8 | 0 | -1.4793E-01 | 8.4895E-02 | 2.2494E-02 | -3.0077E-02 | -3.6114E-03 | 1.0793E-01 | -8.2553E-02 |
| 9 | 1.4475 | -1.1754E-01 | 7.8233E-02 | 2.9966E-02 | 5.4429E-03 | 1.231E-02 | 9.5595E-03 | 5.669E-03 |
| 10 | -5.4726 | -1.9519E-02 | -1.1834E-03 | 9.0235E-03 | -5.9842E-03 | -7.0501E-03 | -1.3675E-03 | 1.7819E-03 |
| 11 | -4.7813 | 4.7774E-02 | -1.7699E-02 | -1.0714E-03 | 6.0697E-04 | 2.9828E-04 | 8.6982E-05 | -3.6152E-05 |
| 12 | -7.0629 | -7.4265E-02 | 1.107E-02 | 1.3182E-04 | -4.4451E-05 | -5.1093E-06 | -1.9921E-06 | 3.1643E-07 |
| 13 | -4.2714 | -4.0628E-02 | 7.1145E-03 | -9.4871E-04 | 5.2096E-05 | -6.0457E-07 | -8.629E-08 | 7.9003E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.156 | mm | 0.0126 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 45.595 deg | 3.284 | mm | 0.0657 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
