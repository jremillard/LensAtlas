# Miniature camera lens, 5 elements, 2.12 mm, f/2.4

- lens: US8780466B2/embodiment-9
- source: US8780466B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.12
- f_number: 2.4
- half_field_deg: 34.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing
system". It has 5 elements and 10 aspheric surfaces. The focal length is 2.12 mm at f/2.4, with a
half field of 34.8 degrees.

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
- Half field: 34.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.076 | air | stop |
| 2 | 1.086 | 0.295 | 1.53 / 55.8 | element 1, asphere |
| 3 | 1.812 | 0.073 | air | asphere |
| 4 | 1.353 | 0.22 | 1.53 / 55.8 | element 2, asphere |
| 5 | 1.429 | 0.139 | air | asphere |
| 6 | -10.582 | 0.368 | 1.535 / 56.3 | element 3, asphere |
| 7 | -0.988 | 0.162 | air | asphere |
| 8 | -0.507 | 0.24 | 1.632 / 23.4 | element 4, asphere |
| 9 | -0.771 | 0.03 | air | asphere |
| 10 | 0.568 | 0.257 | 1.53 / 55.8 | element 5, asphere |
| 11 | 0.505 | 0.4 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.458 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.58867 | -8.0261E-02 | 6.0623E-01 | -1.7218E+00 | 4.0804E+00 | -6.8923E+00 | -1.6901E+01 | 0 |
| 3 | -66.984 | -3.81E-01 | 2.1668E-01 | 6.7679E-01 | -7.2498E+00 | 1.1038E+01 | 5.6134E+01 | 0 |
| 4 | -27.659 | -1.0142E+00 | -3.8787E-01 | 3.4345E+00 | -2.7249E+00 | 7.5682E+00 | -4.9468E+00 | 0 |
| 5 | -1.6151 | -9.9782E-01 | 2.3224E-01 | -1.2878E-01 | -1.8875E+00 | -2.9876E+00 | 8.8042E-01 | 0 |
| 6 | 20 | -1.2957E-01 | -7.5817E-01 | -4.7987E-01 | -1.5941E-01 | -2.9322E-01 | -3.9424E+00 | -2.1219E+00 |
| 7 | -0.12163 | -1.7851E-01 | 4.5005E-01 | -6.8514E-01 | 1.2719E+00 | 4.3919E+00 | -1.2342E+00 | 0 |
| 8 | -3.5814 | -3.6283E-01 | -4.6237E-01 | 1.9507E+00 | -7.7655E-01 | 1.8893E+00 | 2.7844E+00 | -4.0841E+00 |
| 9 | -0.89916 | 6.4676E-01 | -8.0417E-01 | 3.6074E-01 | 7.7822E-01 | 2.1894E-01 | -1.3331E-01 | 1.8339E-01 |
| 10 | -3.9638 | -4.8584E-01 | 1.0193E-01 | -1.1711E-01 | 1.831E-02 | 1.1139E-01 | 1.6245E-01 | -1.4253E-01 |
| 11 | -3.09 | -4.1382E-01 | 1.9383E-01 | -6.2107E-02 | -6.4907E-03 | -1.4557E-03 | 5.606E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.12 | mm | 0.00848 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.48 | mm | 0.0358 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 23.86 | mm | 0.191 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.01 | mm | 0.0161 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.62 | mm | 0.029 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 20.25 | mm | 0.162 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
- **Doubtful value** `f_element5` (calculated 20.7948): weak meniscus element, rounded radii (table
  20.79, printed 20.25).
