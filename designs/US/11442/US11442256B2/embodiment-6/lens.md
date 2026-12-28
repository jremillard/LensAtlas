# Telephoto lens, 5 elements, 14.01 mm, f/3.47

- lens: US11442256B2/embodiment-6
- source: US11442256B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: telephoto lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.01
- f_number: 3.47
- half_field_deg: 9.8
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens assembly,
imaging apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 14.01 mm at f/3.47, with a half field of 9.8 degrees.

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
- Half field: 9.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.559 | air | stop |
| 2 | 3.06 | 2.1 | 1.545 / 56.1 | element 1, asphere |
| 3 | 71.72 | 0.166 | air | asphere |
| 4 | 9.39 | 0.3 | 1.639 / 23.5 | element 2, asphere |
| 5 | 2.726 | 0.618 | air | asphere |
| 6 | 7.005 | 1.266 | 1.544 / 56 | element 3, asphere |
| 7 | 18.391 | 0.125 | air | asphere |
| 8 | infinity | 0.15 | air |  |
| 9 | -10.072 | 0.79 | 1.669 / 19.4 | element 4, asphere |
| 10 | -4.358 | 0.057 | air | asphere |
| 11 | -9.432 | 0.928 | 1.559 / 40.4 | element 5, asphere |
| 12 | 6.756 | 0.64 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 5.306 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.57044 | -1.5539E-03 | -1.2602E-04 | -8.0652E-05 | 2.3159E-05 | -2.5066E-06 | 0 | 0 |
| 3 | 10 | 1.1602E-02 | -9.0853E-03 | 8.3808E-03 | -2.592E-03 | 3.1497E-04 | 0 | 0 |
| 4 | 17.385 | -1.8813E-02 | -6.1298E-03 | 2.1748E-02 | -1.345E-02 | 3.3143E-03 | -3.2407E-04 | 0 |
| 5 | 1.0147 | -3.1823E-02 | 5.255E-03 | 2.2321E-02 | -1.332E-02 | 1.816E-03 | 0 | 0 |
| 6 | 13.445 | -1.4957E-02 | 5.316E-04 | 1.828E-02 | -1.0988E-02 | 2.9583E-03 | -3.7127E-04 | 0 |
| 7 | 0 | -2.6739E-02 | -2.8222E-02 | 6.391E-02 | -4.4781E-02 | 1.6115E-02 | -2.4754E-03 | 0 |
| 9 | 18.451 | 5.9375E-03 | -4.7134E-02 | 7.3023E-02 | -4.9085E-02 | 1.6746E-02 | -2.4504E-03 | -2.3443E-05 |
| 10 | -1.1596 | 9.8345E-03 | -9.1286E-02 | 1.3874E-01 | -1.0929E-01 | 5.0454E-02 | -1.2941E-02 | 1.3904E-03 |
| 11 | 19.75 | -2.3743E-02 | -8.7564E-02 | 1.4627E-01 | -1.1703E-01 | 5.4758E-02 | -1.4107E-02 | 1.5213E-03 |
| 12 | -6.0971 | -1.776E-02 | 4.1786E-03 | 9.1041E-04 | -4.5952E-04 | -1.2597E-04 | 1.1426E-04 | -1.9505E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.01 | mm | 0.056 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.8 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.12 | mm | 0.049 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 20.01 | mm | 0.16 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 10.88 | mm | 0.087 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.9 | mm | 0.0552 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
