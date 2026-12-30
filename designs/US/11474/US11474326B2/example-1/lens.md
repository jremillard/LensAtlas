# Wide-angle lens, 6 elements, 5.75 mm, f/2.28

- lens: US11474326B2/example-1
- source: US11474326B2
- example: Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.75
- f_number: 2.28
- half_field_deg: 12.66
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system".
It has 6 elements and 12 aspheric surfaces. The focal length is 5.75 mm at f/2.28, with a half field
of 12.66 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number 2.28 (focal length divided by entrance pupil diameter).
- Half field: 12.66 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.4433 | 0.9847 | 1.544 / 56.00 | element 1, asphere |
| 2 | 728.5499 | 0.2 | air | asphere |
| 3 | 13.0590 | 0.2336 | 1.661 / 20.40 | element 2, asphere |
| 4 | 2.1141 | 0.1285 | air | asphere |
| 5 | infinity | 0.1001 | air | stop |
| 6 | -36.0676 | 0.2356 | 1.650 / 21.47 | element 3, asphere |
| 7 | -5.4150 | 0.1 | air | asphere |
| 8 | -12.1269 | 0.23 | 1.544 / 56.00 | element 4, asphere |
| 9 | 8.8765 | 0.605 | air | asphere |
| 10 | -47.3505 | 0.3875 | 1.544 / 56.00 | element 5, asphere |
| 11 | 4.0230 | 0.5563 | air | asphere |
| 12 | -10.5945 | 0.6078 | 1.650 / 21.47 | element 6, asphere |
| 13 | -7.2239 | 0.1001 | air | asphere |
| 14 | infinity | 0.21 | 1.519 / 64.20 | filter or cover glass |
| 15 | infinity | 0.5804 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.365 | 8E-03 | 1.7E-02 | -5.4E-02 | 1.41E-01 | -2.23E-01 | 1.97E-01 | -9E-02 | 1.6E-02 | 0 |
| 2 | 0 | 5.5E-02 | -3.7E-02 | -4.7E-02 | 1.23E-01 | -1.51E-01 | 9E-02 | -2.3E-02 | 2E-03 | 0 |
| 3 | 0 | 1.5E-02 | -4.7E-02 | 5.02E-01 | -2.58E+00 | 7.96E+00 | -1.4586E+01 | 1.5821E+01 | -9.32E+00 | 2.307E+00 |
| 4 | -8.148 | -7E-03 | 1.63E-01 | -1.304E+00 | 4.341E+00 | -8.515E+00 | 9.083E+00 | -2.452E+00 | -3.068E+00 | 1.922E+00 |
| 6 | 84.363 | 7E-03 | -8.5E-02 | -5.88E-01 | 1.002E+00 | -1.184E+00 | 1.712E+00 | -1.247E+00 | 0 | 0 |
| 7 | -34.536 | 2.25E-01 | 8.57E-01 | -1.1874E+01 | 9.1722E+01 | -4.36916E+02 | 1.301853E+03 | -2.35642E+03 | 2.362081E+03 | -1.00398E+03 |
| 8 | 84.778 | 1.12E-01 | 2.74E-01 | -9.66E-01 | 6.41E+00 | -1.9477E+01 | 3.1752E+01 | -2.8594E+01 | 1.1168E+01 | 0 |
| 9 | 98.9 | -1.41E-01 | 2.82E-01 | -5.66E-01 | 3.297E+00 | -9.778E+00 | 1.622E+01 | -1.4129E+01 | 4.842E+00 | 0 |
| 10 | 99 | -2.29E-01 | -8.1E-02 | 6.95E-01 | -2.066E+00 | 3.613E+00 | -3.636E+00 | 2.059E+00 | -6.04E-01 | 7.1E-02 |
| 11 | -63.019 | -8.8E-02 | -3.5E-02 | 9.7E-02 | -1.39E-01 | 1.37E-01 | -8.2E-02 | 2.8E-02 | -5E-03 | 0 |
| 12 | -99 | -1.02E-01 | 1.05E-01 | -6.9E-02 | 1.9E-02 | 0 | 1E-03 | -1E-03 | 0 | 0 |
| 13 | 0 | -1.28E-01 | 1.24E-01 | -1.2E-01 | 9.5E-02 | -5.4E-02 | 2E-02 | -5E-03 | 1E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.75 | mm | 0.023 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 85 percent of the aperture meet within 4.9 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, none,
  5, 6, 7, 8, 9, 10, 11, 12, 13, 14.
