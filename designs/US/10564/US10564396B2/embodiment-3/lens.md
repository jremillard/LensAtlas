# Wide-angle lens, 5 elements, 1.95 mm, f/2.2

- lens: US10564396B2/embodiment-3
- source: US10564396B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.95
- f_number: 2.2
- half_field_deg: 60.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Five-piece optical lens system
with a wide field of view". It has 5 elements and 10 aspheric surfaces. The focal length is 1.95 mm
at f/2.2, with a half field of 60.5 degrees.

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
- Half field: 60.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 4.355 | 0.239 | 1.544 / 56 | element 1, asphere |
| 3 | 1.206 | 0.431 | air | asphere |
| 4 | infinity | 0.015 | air | stop |
| 5 | 7.801 | 0.586 | 1.544 / 56 | element 2, asphere |
| 6 | -0.962 | 0.034 | air | asphere |
| 7 | 2.82 | 0.232 | 1.661 / 20.4 | element 3, asphere |
| 8 | 1.31 | 0.126 | air | asphere |
| 9 | 15.368 | 0.876 | 1.544 / 56 | element 4, asphere |
| 10 | -1.234 | 0.51 | air | asphere |
| 11 | 3.532 | 0.57 | 1.661 / 20.4 | element 5, asphere |
| 12 | 1.034 | 0.435 | air | asphere |
| 13 | infinity | 0.11 | 1.517 / 64.2 |  |
| 14 | infinity | 0.211 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 9.6723 | 4.3859E-01 | -5.0774E-01 | 5.3947E-01 | -3.177E-01 | -1.252E-01 | 1.2916E-01 |
| 3 | 2.8918 | 6.467E-01 | -4.5381E-01 | 1.9094E+00 | -9.8293E+00 | 4.3193E+01 | -7.5158E+01 |
| 5 | -23.749 | -4.6974E-02 | -3.3845E-01 | 2.5027E-01 | -3.5298E+00 | 5.1526E+00 | -1.6906E+00 |
| 6 | -2.1456 | -2.1751E-01 | -3.4902E-01 | 2.0335E+00 | -1.1937E+01 | 2.4954E+01 | -2.0731E+01 |
| 7 | 7.2938 | -4.7478E-01 | 9.7155E-01 | -2.106E+00 | 1.8556E+00 | -3.8427E-02 | -5.0287E-01 |
| 8 | -6.9348 | -1.8694E-01 | 6.1261E-01 | -1.0486E+00 | 8.6798E-01 | -2.727E-01 | 3.366E-03 |
| 9 | 77.717 | 1.3915E-01 | -2.2566E-01 | 6.7755E-01 | -1.0352E+00 | 7.5831E-01 | -2.1487E-01 |
| 10 | -0.91395 | -6.4427E-02 | 1.6803E-01 | -9.2834E-02 | -1.3955E-01 | 2.5958E-01 | -9.4437E-02 |
| 11 | -70.293 | -4.5703E-01 | 2.5625E-01 | -1.2547E-01 | 1.8339E-02 | -5.1094E-02 | 3.1348E-02 |
| 12 | -7.1893 | -2.0361E-01 | 1.4559E-01 | -7.5488E-02 | 2.2465E-02 | -3.866E-03 | 3.05E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.95 | mm | 0.0078 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.14 | mm | 0.0251 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.61 | mm | 0.0129 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.91 | mm | 0.0313 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.13 | mm | 0.017 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.41 | mm | 0.0193 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful values** `f_element3` (calculated -3.94223), `f_element5` (calculated -2.43271):
  printed focal length is about 1% off the listed radii and index (n=1.661 element), apparently
  computed with another index.
