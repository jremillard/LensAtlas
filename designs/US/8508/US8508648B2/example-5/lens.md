# Miniature camera lens, 4 elements, 3.612 mm, f/2.29

- lens: US8508648B2/example-5
- source: US8508648B2
- example: Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.612
- f_number: 2.29
- half_field_deg: 38.13
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Optical Logic Inc. from the patent "Imaging lens". It has 4 elements and
8 aspheric surfaces. The focal length is 3.612 mm at f/2.29, with a half field of 38.13 degrees.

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
- Half field: 38.13 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 2.04 | 0.7425 | 1.5247 / 56.2 | element 1, asphere |
| 3 | 10.395 | 0.1749 | air | asphere |
| 4 | 4.48 | 0.2797 | 1.585 / 30 | element 2, asphere |
| 5 | 2.753 | 0.6125 | air | asphere |
| 6 | -1.508 | 0.555 | 1.5434 / 56 | element 3, asphere |
| 7 | -1.151 | 0.1903 | air | asphere |
| 8 | 0.728 | 0.4327 | 1.5247 / 56.2 | element 4, asphere |
| 9 | 0.534 | 0.5 | air | asphere |
| 10 | infinity | 0.3 | 1.51633 / 64.1 |  |
| 11 | infinity | 0.9733 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 2 | -2.896754E-02 | -1.042E-01 | 1.524755E-01 | -1.632185E-01 | 0 | 0 | 0 |
| 3 | 0 | -2.24312E-01 | -2.895193E-04 | 5.421253E-06 | -3.314123E-02 | 0 | 0 | 0 |
| 4 | 0 | -3.935142E-01 | -9.87119E-02 | 2.049768E-01 | -4.948524E-02 | 0 | 0 | 0 |
| 5 | 3.458396 | -1.718242E-01 | -2.123249E-01 | 5.809015E-01 | -6.299274E-01 | 3.369537E-01 | -7.855216E-02 | 0 |
| 6 | -21.83891 | -9.955067E-02 | 8.655396E-02 | -7.216926E-02 | -8.119747E-02 | 3.160869E-01 | -2.913983E-01 | 8.115157E-02 |
| 7 | -0.8975433 | -2.142795E-01 | 7.806568E-01 | -1.171224E+00 | 8.201011E-01 | -1.334767E-01 | -1.090951E-01 | 3.971503E-02 |
| 8 | -7.308702 | -1.966497E-01 | 1.203847E-01 | -5.701863E-02 | 1.987578E-02 | -4.072236E-03 | 3.397834E-04 | 0 |
| 9 | -4.01449 | -1.539383E-01 | 9.334127E-02 | -4.865596E-02 | 1.752907E-02 | -3.940954E-03 | 4.915556E-04 | -2.639107E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.612 | mm | 0.0144 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
