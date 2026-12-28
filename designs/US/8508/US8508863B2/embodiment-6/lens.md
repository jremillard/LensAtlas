# Miniature camera lens, 4 elements, 2.17 mm, f/2.12

- lens: US8508863B2/embodiment-6
- source: US8508863B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.17
- f_number: 2.12
- half_field_deg: 36.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image lens system". It has 4
elements and 8 aspheric surfaces. The focal length is 2.17 mm at f/2.12, with a half field of 36.5
degrees.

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
- Half field: 36.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.04061 | 0.422 | 1.544 / 55.9 | element 1, asphere |
| 2 | -4.527 | -0.04 | air | asphere |
| 3 | infinity | 0.4 | air | stop |
| 4 | -4.1256 | 0.236 | 1.64 / 23.3 | element 2, asphere |
| 5 | 4.0503 | 0.146 | air | asphere |
| 6 | -1.82746 | 0.57 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.57462 | 0.03 | air | asphere |
| 8 | 0.93634 | 0.3 | 1.544 / 55.9 | element 4, asphere |
| 9 | 0.47495 | 0.6 | air | asphere |
| 10 | infinity | 0.21 | 1.516 / 64.1 |  |
| 11 | infinity | 0.436 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.45472 | -9.96231E-02 | -3.79695E-01 | 3.93559E-01 | -1.68411E+00 | 0 | 0 | 0 |
| 2 | -78.9932 | -4.43364E-01 | 1.12442E-01 | -1.0935E+00 | 1.63327E+00 | 0 | 0 | 0 |
| 4 | -15.7621 | -8.75475E-01 | 2.40491E-01 | 4.00668E-01 | -1.53224E-01 | 3.47448E+00 | 0 | 0 |
| 5 | -90 | -3.03125E-01 | -1.24266E-01 | 2.79367E-01 | 0 | 0 | 0 | 0 |
| 6 | 4.02138 | 7.34575E-01 | -3.82659E+00 | 1.87624E+01 | -6.3827E+01 | 1.3403E+02 | -1.48739E+02 | 6.77632E+01 |
| 7 | -4.16412 | -8.34436E-01 | 1.7328E+00 | -2.1501E+00 | -4.48594E-01 | 4.6409E+00 | -2.78609E+00 | -3.05097E-01 |
| 8 | -6.55019 | -1.67469E-01 | 1.33907E-01 | -1.30106E-01 | 1.3667E-01 | -8.41445E-02 | 2.50037E-02 | -2.74831E-03 |
| 9 | -4.11699 | -2.10292E-01 | 1.85877E-01 | -1.47742E-01 | 7.61544E-02 | -1.91329E-02 | 3.93397E-04 | 4.82787E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.17 | mm | 0.00868 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.64 | mm | 0.0211 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.16 | mm | 0.0253 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.33 | mm | 0.0106 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.3 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
