# Miniature camera lens, 3 elements, 3.87 mm, f/2.07

- lens: US8582219B2/table-4
- source: US8582219B2
- example: Table 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.87
- f_number: 2.07
- half_field_deg: 31.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Optical lens assembly for image
capture". It has 3 elements and 6 aspheric surfaces. The focal length is 3.87 mm at f/2.07, with a
half field of 31.4 degrees.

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
- Half field: 31.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.174 | air | stop |
| 2 | -100 | 1.192 | 1.544 / 55.9 | element 1, asphere |
| 3 | -1.53443 | 0.848 | air | asphere |
| 4 | -0.67672 | 0.559 | 1.632 / 23.4 | element 2, asphere |
| 5 | -1.49606 | 0.05 | air | asphere |
| 6 | 1.57894 | 1.377 | 1.544 / 55.9 | element 3, asphere |
| 7 | 5.2831 | 0.989 | air | asphere |
| 8 | infinity | 0.3 | 1.517 / 64.2 |  |
| 9 | infinity | 0.895 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1 | -7.36783E-02 | -2.32643E-02 | -3.51508E-02 | 3.97775E-02 | -4.59866E-02 | 1.1672E-02 | 0 |
| 3 | -0.656172 | -3.29288E-02 | 4.59297E-03 | -1.24066E-02 | 5.67279E-03 | 1.11498E-03 | -3.63634E-03 | 1.10122E-03 |
| 4 | -2.19285 | 4.88389E-02 | 2.52419E-02 | -1.31428E-02 | 3.8639E-03 | -5.95534E-04 | 2.60397E-05 | -2.83542E-07 |
| 5 | -4.87703 | 3.16067E-04 | 3.12248E-02 | -9.69527E-03 | -1.30219E-03 | 1.54109E-03 | -2.52709E-04 | 3.27559E-07 |
| 6 | -5.78355 | 1.72432E-02 | -3.19476E-03 | -6.11005E-04 | 2.49032E-04 | -8.71114E-05 | 1.94894E-05 | -2.11371E-06 |
| 7 | 2.44343 | 1.58431E-02 | -1.21076E-03 | -9.04997E-04 | -2.34949E-04 | 1.5754E-04 | -2.81299E-05 | 1.76891E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.87 | mm | 0.0155 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.85 | mm | 0.0228 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.66 | mm | 0.0213 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.66 | mm | 0.0293 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
