# Miniature camera lens, 4 elements, 1.81 mm, f/2.08

- lens: US9442268B2/embodiment-6
- source: US9442268B2
- example: Embodiment 6, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.81
- f_number: 2.08
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Annular optical element and
optical photographing lens assembly". It has 4 elements and 8 aspheric surfaces. The focal length is
1.81 mm at f/2.08, with a half field of 35 degrees.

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
- Half field: 35.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.124 | air | stop |
| 2 | 0.769 | 0.419 | 1.544 / 55.9 | element 1, asphere |
| 3 | 3.518 | 0.107 | air | asphere |
| 4 | -79.504 | 0.2 | 1.64 / 23.3 | element 2, asphere |
| 5 | 2.325 | 0.155 | air | asphere |
| 6 | -2.974 | 0.406 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.416 | 0.045 | air | asphere |
| 8 | 42.505 | 0.206 | 1.544 / 55.9 | element 4, asphere |
| 9 | 0.45 | 0.3 | air | asphere |
| 10 | infinity | 0.2 | 1.517 / 64.2 |  |
| 11 | infinity | 0.225 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.68076 | 1.9352E-01 | -2.1566E-01 | 3.8076E+00 | -1.3505E+01 | 0 | 0 | 0 |
| 3 | -66.511 | -2.3536E-01 | -3.1579E+00 | 5.5043E+00 | -1.7744E+01 | 0 | 0 | 0 |
| 4 | 1 | -1.166E+00 | -4.1824E+00 | 4.5404E+00 | 7.2926E+01 | -1.7017E+02 | 0 | 0 |
| 5 | 18.053 | -3.6697E-01 | -2.6543E+00 | 7.3984E+00 | 0 | 0 | 0 | 0 |
| 6 | 28.829 | 6.8299E-01 | -3.4056E+00 | 5.4196E+01 | -4.0908E+02 | 1.5752E+03 | -3.1587E+03 | 2.4643E+03 |
| 7 | -4.064 | -6.7244E-01 | 1.0879E+00 | 1.7908E+01 | -4.2233E+01 | -3.0832E+01 | 1.6119E+02 | -1.2194E+02 |
| 8 | -90 | -1.9155E+00 | 7.8225E+00 | -1.805E+01 | 2.7918E+01 | -2.7604E+01 | 1.5482E+01 | -3.7215E+00 |
| 9 | -7.5531 | -1.2374E+00 | 3.7692E+00 | -8.5627E+00 | 1.2803E+01 | -1.2114E+01 | 6.476E+00 | -1.4598E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.81 | mm | 0.00724 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.72 | mm | 0.0138 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.53 | mm | 0.0282 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.84 | mm | 0.00672 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -0.84 | mm | 0.00672 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
