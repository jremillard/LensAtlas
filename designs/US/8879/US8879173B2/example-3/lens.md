# Miniature camera lens, 4 elements, 3.93 mm, f/2.9

- lens: US8879173B2/example-3
- source: US8879173B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.93
- f_number: 2.9
- half_field_deg: 35.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Optical Logic Inc. from the patent "Imaging lens". It has 4 elements and
8 aspheric surfaces. The focal length is 3.93 mm at f/2.9, with a half field of 35.6 degrees.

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
- Half field: 35.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.311 | 0.34 | 1.6142 / 26 | element 1, asphere |
| 2 | 1.394 | 0.15 | air | asphere |
| 3 | infinity | 0 | air | stop |
| 4 | 1.171 | 0.5 | 1.5247 / 56.2 | element 2, asphere |
| 5 | -448.146 | 1.125 | air | asphere |
| 6 | -0.564 | 0.35 | 1.6142 / 26 | element 3, asphere |
| 7 | -1.077 | 0.02 | air | asphere |
| 8 | 1.034 | 0.86 | 1.5247 / 56.2 | element 4, asphere |
| 9 | 2.279 | 0.28 | air | asphere |
| 10 | infinity | 0.3 | 1.5163 / 64.1 |  |
| 11 | infinity | 1.19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.498 | -1.797E-01 | 1.277E-02 | 5.926E-02 | -1.094E-01 | -8.485E-03 | 1.904E-01 | -1.239E-01 |
| 2 | -6.792 | -7.812E-02 | -1.932E-01 | 9.959E-02 | 2.974E-01 | 4.604E-02 | -7.646E-01 | 4.631E-01 |
| 4 | -3.15 | 1.061E-01 | -1.101E-02 | 3.822E-02 | 6.795E-02 | -8.034E-02 | -3.957E-02 | 4.689E-01 |
| 5 | -3177 | 5.913E-02 | 9.353E-02 | 2.253E-02 | -1.251E-01 | -7.006E-02 | -7.831E-02 | 9.236E-01 |
| 6 | -3.005 | -3.025E-01 | -9.499E-02 | 1.924E-02 | 4.319E-02 | -3.088E-04 | -3.308E-02 | 6.897E-02 |
| 7 | -3.065 | -1.119E-01 | -2.037E-02 | 1.041E-02 | 1.549E-02 | 9.212E-03 | 2.063E-03 | -3.528E-03 |
| 8 | -7.241 | -5.166E-03 | -1.886E-03 | 3.678E-04 | 8.219E-05 | -3.132E-06 | -4.627E-06 | 3.669E-07 |
| 9 | -10.99 | -1.009E-02 | -9.874E-04 | 5.96E-05 | 1.283E-05 | 2.616E-06 | 6.416E-07 | -2.415E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.93 | mm | 0.0157 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.66 | mm | 0.0533 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.23 | mm | 0.0178 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -2.6 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.91 | mm | 0.0233 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
