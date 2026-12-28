# Miniature camera lens, 5 elements, 3.94 mm, f/2.13

- lens: US9638894B2/embodiment-3
- source: US9638894B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.94
- f_number: 2.13
- half_field_deg: 40.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing device and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 3.94 mm at f/2.13, with a half field of 40.3 degrees.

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
- Half field: 40.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.298 | air | stop |
| 2 | 1.556 | 0.634 | 1.53 / 55.8 | element 1, asphere |
| 3 | 29.282 | 0.035 | air | asphere |
| 4 | 13.172 | 0.22 | 1.632 / 23.4 | element 2, asphere |
| 5 | 2.92 | 0.35 | air | asphere |
| 6 | 12.918 | 0.335 | 1.544 / 55.9 | element 3, asphere |
| 7 | -24.774 | 0.678 | air | asphere |
| 8 | 46.263 | 0.68 | 1.632 / 23.4 | element 4, asphere |
| 9 | 7.68 | 0.063 | air | asphere |
| 10 | 1.626 | 0.765 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.36 | 0.5 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.241 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.094846 | 2.7862E-03 | 9.6927E-04 | 4.2508E-02 | -9.7624E-02 | 3.3297E-02 | 9.137E-02 | -8.4032E-02 |
| 3 | -90 | -1.1851E-01 | 4.6889E-01 | -8.6302E-01 | 8.0522E-01 | -4.7369E-01 | 5.925E-02 | 4.7943E-02 |
| 4 | -90 | -1.5803E-01 | 6.3554E-01 | -1.163E+00 | 1.1912E+00 | -7.5007E-01 | 1.3982E-01 | 7.0116E-02 |
| 5 | -34.811 | 1.1299E-01 | -4.9741E-02 | 2.3297E-01 | -5.5363E-01 | 6.7976E-01 | -4.165E-01 | 1.2116E-01 |
| 6 | -40.02 | -1.459E-01 | 8.708E-02 | -1.8366E-01 | 2.3011E-01 | -1.8752E-01 | 5.8603E-02 | 2.4045E-02 |
| 7 | -1 | -9.9913E-02 | -5.8122E-02 | 1.5006E-01 | -2.7005E-01 | 3.0752E-01 | -1.9958E-01 | 6.3465E-02 |
| 8 | -68.947 | 9.3703E-02 | -1.7987E-01 | 1.5739E-01 | -1.2764E-01 | 7.1398E-02 | -2.4103E-02 | 3.4511E-03 |
| 9 | -1 | -1.7529E-02 | -3.3935E-04 | -7.3185E-03 | 3.6326E-03 | -9.5196E-04 | 1.5067E-04 | -1.0272E-05 |
| 10 | -3.1045 | -2.4042E-01 | 1.0357E-01 | -2.7466E-02 | 4.9401E-03 | -5.6553E-04 | 3.6521E-05 | -1.0055E-06 |
| 11 | -1.129 | -2.2519E-01 | 9.9472E-02 | -3.3735E-02 | 7.553E-03 | -1.0179E-03 | 7.343E-05 | -2.1557E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.94 | mm | 0.0158 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.08 | mm | 0.0246 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.98 | mm | 0.0478 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 15.65 | mm | 0.125 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -14.67 | mm | 0.117 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1238.12 | mm | 9.9 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element5` (calculated 1150.36): nearly powerless element (f about 1150 from
  the rounded radii and index), printed 1238.12 is too sensitive to reproduce.
