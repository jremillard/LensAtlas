# Miniature camera lens, 5 elements, 2.77 mm, f/2.05

- lens: US9557535B1/embodiment-4
- source: US9557535B1
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.77
- f_number: 2.05
- half_field_deg: 39.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical system,
image capturing device and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 2.77 mm at f/2.05, with a half field of 39.1 degrees.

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
- Half field: 39.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.43 | 0.289 | 1.544 / 55.9 | element 1, asphere |
| 2 | -8.328 | 0.13 | air | asphere |
| 3 | infinity | -0.1 | air | stop |
| 4 | 2.203 | 0.386 | 1.544 / 55.9 | element 2, asphere |
| 5 | 3.918 | 0.279 | air | asphere |
| 6 | -10.828 | 0.281 | 1.639 / 23.5 | element 3, asphere |
| 7 | 3.235 | 0.074 | air | asphere |
| 8 | 5.039 | 1.192 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.795 | 0.23 | air | asphere |
| 10 | 24.613 | 0.364 | 1.544 / 55.9 | element 5, asphere |
| 11 | 0.767 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.322 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.2457 | -6.4092E-03 | 1.4197E-01 | 1.7108E-01 | -8.1458E-01 | 1.1226E+00 | -5.1314E-01 | 0 |
| 2 | -83.983 | 2.3786E-01 | 1.9352E-01 | -8.8723E-01 | 2.8901E+00 | -4.8815E+00 | 4.0944E+00 | 0 |
| 4 | -21.892 | 4.0565E-01 | -2.3253E-01 | -5.1548E-01 | 1.6152E+00 | -1.5552E+00 | 0 | 0 |
| 5 | -11.312 | -3.1235E-01 | 9.4763E-02 | -3.9859E-01 | -7.0929E-02 | 1.0598E-01 | 0 | 0 |
| 6 | -12.458 | -6.7412E-01 | 4.851E-01 | -1.1822E+00 | 9.9863E-01 | 2.13E-01 | 0 | 0 |
| 7 | -68.642 | -2.5494E-01 | 1.0683E-01 | 3.2614E-01 | -6.1982E-01 | 3.7189E-01 | 0 | 0 |
| 8 | 19.619 | -6.7706E-02 | 1.8297E-01 | -3.4156E-01 | 8.2954E-01 | -1.4648E+00 | 1.2585E+00 | -4.2627E-01 |
| 9 | -4.6478 | -3.2271E-01 | 6.6808E-01 | -9.2915E-01 | 8.9581E-01 | -4.1587E-01 | 7.0266E-02 | 0 |
| 10 | -34.021 | -2.4056E-01 | 6.3696E-02 | 5.8724E-02 | -7.5306E-02 | 4.4538E-02 | -1.276E-02 | 1.3836E-03 |
| 11 | -4.9897 | -1.6197E-01 | 9.9118E-02 | -4.0654E-02 | 7.6499E-03 | 3.4843E-04 | -3.9183E-04 | 4.5509E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.77 | mm | 0.0111 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.09 | mm | 0.0487 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 8.57 | mm | 0.0686 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.87 | mm | 0.031 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.36 | mm | 0.0109 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.46 | mm | 0.0117 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
