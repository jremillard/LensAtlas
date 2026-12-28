# Miniature camera lens, 5 elements, 2.14 mm, f/2.8

- lens: US8908288B2/embodiment-9
- source: US8908288B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.14
- f_number: 2.8
- half_field_deg: 34.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 2.14 mm at f/2.8, with a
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
| 1 | infinity | 0.006 | air | stop |
| 2 | 2.594 | 0.356 | 1.544 / 55.9 | element 1, asphere |
| 3 | 62.194 | 0.11 | air | asphere |
| 4 | 2.025 | 0.324 | 1.544 / 55.9 | element 2, asphere |
| 5 | 12.891 | 0.105 | air | asphere |
| 6 | 231.03 | 0.27 | 1.632 / 23.4 | element 3, asphere |
| 7 | 2.513 | 0.218 | air | asphere |
| 8 | -3.398 | 0.683 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.561 | 0.05 | air | asphere |
| 10 | 4.453 | 0.501 | 1.583 / 30.2 | element 5, asphere |
| 11 | 0.571 | 0.375 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.125 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -20.095 | -7.5972E-02 | -6.0096E-01 | 2.0453E+00 | -1.4697E+01 | 5.6231E-01 | 5.4807E-03 |
| 3 | -50 | -8.5969E-01 | -5.9495E-01 | 2.8291E+00 | -9.9027E+00 | -5.9214E-02 | 1.3692E-01 |
| 4 | -21.403 | -4.5346E-01 | -1.1971E+00 | -4.4368E-01 | 3.055E-01 | 2.2322E+00 | -5.4079E+00 |
| 5 | -50 | -5.1447E-01 | 1.8239E-02 | -1.6531E+00 | 4.8368E+00 | -2.0724E+00 | 8.0262E-02 |
| 6 | -50 | -9.0657E-01 | 1.3287E+00 | -9.928E-01 | 2.6188E+00 | -2.2998E+00 | 0 |
| 7 | -1 | -5.0101E-01 | 7.8753E-01 | -6.4419E-01 | 2.274E-01 | 1.2788E-01 | 0 |
| 8 | -1 | 1.1237E-01 | -2.6602E-01 | 1.7074E-01 | 2.8315E-01 | -1.3795E-01 | -1.0057E-02 |
| 9 | -3.2847 | -3.2414E-01 | 3.2139E-01 | -1.5709E-01 | -5.5291E-02 | 2.5178E-01 | -6.1133E-02 |
| 10 | -1 | -1.2209E-01 | -2.9346E-01 | 5.0458E-01 | -2.2138E-01 | -1.3845E-01 | 9.804E-02 |
| 11 | -5.2198 | -1.2311E-01 | 2.2392E-03 | 5.2424E-02 | -2.7372E-02 | -3.8515E-03 | 3.5376E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.14 | mm | 0.00856 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.96 | mm | 0.0397 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.37 | mm | 0.035 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.02 | mm | 0.0322 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.14 | mm | 0.00912 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.18 | mm | 0.00944 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
