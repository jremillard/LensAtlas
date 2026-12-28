# Miniature camera lens, 4 elements, 3.56 mm, f/2.58

- lens: US8878975B2/embodiment-2
- source: US8878975B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.56
- f_number: 2.58
- half_field_deg: 38.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image optical lens system".
It has 4 elements and 8 aspheric surfaces. The focal length is 3.56 mm at f/2.58, with a half field
of 38.5 degrees.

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
- Half field: 38.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.2789 | 0.568 | 1.544 / 55.9 | element 1, asphere |
| 2 | -13.6698 | 0.004 | air | asphere |
| 3 | infinity | 0.037 | air | stop |
| 4 | -3.5421 | 0.283 | 1.65 / 21.4 | element 2, asphere |
| 5 | -181.8182 | 0.474 | air | asphere |
| 6 | -2.33641 | 1.042 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.1115 | 0.466 | air | asphere |
| 8 | -2.54461 | 0.32 | 1.544 / 55.9 | element 4, asphere |
| 9 | 2.00987 | 0.5 | air | asphere |
| 10 | infinity | 0.11 | 1.517 / 64.2 |  |
| 11 | infinity | 0.307 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.626957 | 8.03981E-03 | -5.17989E-02 | 4.90785E-02 | -3.00999E-01 | 0 | 0 | 0 |
| 2 | -50 | -5.43215E-02 | -1.99449E-02 | -2.08089E-01 | 1.0053E-01 | 0 | 0 | 0 |
| 4 | -33.7851 | 1.77191E-01 | -1.17447E-03 | 4.35262E-02 | -1.89814E-02 | 5.46544E-02 | 0 | 0 |
| 5 | -50 | 3.63911E-01 | -7.67522E-02 | 2.65532E-01 | 0 | 0 | 0 | 0 |
| 6 | 2.97722 | -2.93012E-02 | 1.45347E-02 | -5.21446E-02 | -2.88862E-01 | 4.31401E-01 | -5.29572E-02 | -3.44417E-01 |
| 7 | -3.95897 | -1.5342E-01 | 1.1026E-01 | -3.98244E-02 | -1.30461E-02 | 9.83272E-03 | 2.00489E-03 | -1.77343E-03 |
| 8 | -1.73859 | -7.22113E-02 | 3.04849E-02 | -1.8333E-03 | -5.23816E-04 | -1.20641E-04 | 4.45191E-05 | -1.52191E-06 |
| 9 | -14.6948 | -7.37793E-02 | 2.9347E-02 | -8.53251E-03 | 1.31579E-03 | -2.91718E-05 | -1.88008E-05 | 1.70109E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.56 | mm | 0.0142 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.18 | mm | 0.0174 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.56 | mm | 0.0445 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.01 | mm | 0.0161 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
