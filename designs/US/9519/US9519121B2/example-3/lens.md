# Wide-angle lens, 5 elements, 1.175 mm, f/2.43

- lens: US9519121B2/example-3
- source: US9519121B2
- example: Example 3, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, odd asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.175
- f_number: 2.43
- half_field_deg: 105.8
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 5 elements and 6 aspheric surfaces. The focal length is 1.175 mm at f/2.43, with a half field of
105.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 105.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.62697 | 0.79999 | 1.7725 / 49.6 | element 1 |
| 2 | 2.6 | 1.3413 | air |  |
| 3 | -8.77389 | 0.59999 | 1.53391 / 55.89 | element 2, asphere |
| 4 | 0.85236 | 0.50001 | air | asphere |
| 5 | 1.52619 | 1.34321 | 1.61399 / 25.53 | element 3, asphere |
| 6 | 10989.01099 | 0.10244 | air | asphere |
| 7 | infinity | 0.14946 | air | stop |
| 8 | 2.28988 | 0.40001 | 1.61399 / 25.53 | element 4, asphere |
| 9 | 0.75 | 1.79999 | 1.53391 / 55.89 | element 5, conic |
| 10 | -1.39575 | 2.00001 | air | asphere |
| 11 | infinity | 0.8 | 1.5168 / 64.2 |  |
| 12 | infinity | 0.0116 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 |
|---|---|---|---|---|---|---|
| 3 | -1 | -2.731503E-02 | -8.3576366E-03 | 9.5427273E-03 | 4.0010476E-03 | -2.2043143E-03 |
| 4 | -1 | -2.0941035E-01 | 1.4273573E-01 | -1.6601097E-01 | 1.4827457E-02 | 6.4026323E-02 |
| 5 | -1 | -6.7484716E-02 | 6.5256916E-02 | 2.9340677E-02 | -2.2534782E-01 | 1.5425375E-01 |
| 6 | -1 | 1.3866239E-01 | -9.186402E-01 | 2.3639788E+00 | -2.8965973E+00 | 1.4176429E+00 |
| 8 | -1 | -2.4548887E-01 | 9.2042464E-01 | -2.0221613E+00 | 2.1377845E+00 | -8.6931212E-01 |
| 9 | -2 | 0 | 0 | 0 | 0 | 0 |
| 10 | -1 | 3.026248E-02 | -3.7012788E-02 | 2.9593298E-02 | 1.0837913E-02 | -1.1598089E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.175 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
