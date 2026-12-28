# Miniature camera lens, 4 elements, 4.598 mm, f/2.8

- lens: US8477434B2/example-2
- source: US8477434B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.598
- f_number: 2.8
- half_field_deg: 31.99
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Optical Logic Inc. from the patent "Imaging lens". It has 4 elements and
8 aspheric surfaces. The focal length is 4.598 mm at f/2.8, with a half field of 31.99 degrees.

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
- Half field: 31.99 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 1.96 | 0.8 | 1.5247 / 56.2 | element 1, asphere |
| 3 | -3.14 | 0.08 | air | asphere |
| 4 | 190 | 0.3 | 1.6142 / 26 | element 2, asphere |
| 5 | 1.83 | 1.27 | air | asphere |
| 6 | -2.71 | 0.45 | 1.585 / 29 | element 3, asphere |
| 7 | -2.58 | 0.05 | air | asphere |
| 8 | 0.937 | 0.45 | 1.5247 / 56.2 | element 4, asphere |
| 9 | 0.845 | 0.7 | air | asphere |
| 10 | infinity | 0.3 | 1.51633 / 64.12 |  |
| 11 | infinity | 0.8828 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.523272 | -3.674821E-02 | -5.362241E-02 | 2.784044E-02 | -4.372975E-02 | 0 | 0 | 0 |
| 3 | -30.27857 | -7.891662E-02 | -3.452228E-02 | 8.05661E-02 | -5.732529E-02 | 0 | 0 | 0 |
| 4 | -9972116000000000000000000000000000000000 | -5.972871E-02 | -1.85456E-02 | 1.097227E-01 | -1.673134E-02 | -4.21046E-02 | 8.864766E-03 | 0 |
| 5 | -7.325117 | 4.277749E-02 | 1.01459E-02 | 2.544319E-02 | -6.958692E-02 | 1.667694E-01 | -1.092939E-01 | 0 |
| 6 | -74.44598 | 6.562546E-02 | -5.667216E-02 | -1.987852E-03 | -1.433377E-03 | -4.663016E-05 | 2.676482E-03 | -1.17227E-03 |
| 7 | 0.7784563 | 9.590598E-02 | -3.538124E-02 | -1.066958E-02 | 2.360861E-03 | 1.114033E-03 | 7.983932E-05 | -1.405408E-04 |
| 8 | -3.924204 | -8.876516E-02 | 2.091896E-03 | 3.54633E-03 | -1.020165E-04 | -4.365898E-05 | -1.324021E-05 | 2.262549E-06 |
| 9 | -2.96757 | -1.026086E-01 | 2.583143E-02 | -3.530498E-03 | 4.411777E-06 | 4.450544E-05 | -1.563105E-06 | -1.917588E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.598 | mm | 0.0184 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
