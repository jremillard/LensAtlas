# Miniature camera lens, 2 elements, 2.57 mm, f/2.8

- lens: US8736986B2/embodiment-2
- source: US8736986B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 2
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.57
- f_number: 2.8
- half_field_deg: 33.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing lens assembly".
It has 2 elements and 4 aspheric surfaces. The focal length is 2.57 mm at f/2.8, with a half field
of 33.5 degrees.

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
- Half field: 33.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.056 | air | stop |
| 2 | 1.507 | 0.647 | 1.544 / 55.9 | element 1, asphere |
| 3 | -7.407 | 0.673 | air | asphere |
| 4 | 10.972 | 0.987 | 1.64 / 23.3 | element 2, asphere |
| 5 | 2.759 | 0.3 | air | asphere |
| 6 | infinity | 0.3 | 1.517 / 64.2 |  |
| 7 | infinity | 0.284 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.80753 | -2.2441E-01 | 2.5258E+00 | -1.855E+01 | 5.2727E+01 | -4.4931E+01 | 6.0882E-09 | 0 |
| 3 | 0 | -1.8039E-01 | -5.0889E-01 | 8.8276E-01 | -9.2141E-01 | -1.1009E+00 | 9.4253E-09 | 0 |
| 4 | 0 | -5.1489E-01 | -2.6634E-01 | 7.4862E+00 | -4.3816E+01 | 9.6115E+01 | -7.8405E+01 | -2.5782E+00 |
| 5 | 0.64531 | -2.0233E-01 | 1.4108E-01 | -1.9887E-01 | 1.564E-01 | -6.2126E-02 | 7.8267E-03 | 8.7391E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.57 | mm | 0.0103 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.36 | mm | 0.0189 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.04 | mm | 0.0483 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
