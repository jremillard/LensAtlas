# Wide-angle lens, 5 elements, 1.913 mm, f/2.4

- lens: US9235031B2/embodiment-10
- source: US9235031B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.913
- f_number: 2.4
- half_field_deg: 49.85
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Glory Science Co., Ltd. from the patent "Wide-angle image taking lens system".
It has 5 elements and 10 aspheric surfaces. The focal length is 1.913 mm at f/2.4, with a half field
of 49.85 degrees.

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
- Half field: 49.85 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.6858 | 0.25 | 1.515 / 57 | element 1, asphere |
| 2 | 2.7459 | 0.28 | air | asphere |
| 3 | infinity | 0.03 | air | stop |
| 4 | 3.9712 | 0.35 | 1.533 / 55.7 | element 2, asphere |
| 5 | 50 | 0.11 | air | asphere |
| 6 | 3.4137 | 0.25 | 1.642 / 22 | element 3, asphere |
| 7 | 2.5472 | 0.06 | air | asphere |
| 8 | -20 | 1.07 | 1.544 / 56.5 | element 4, asphere |
| 9 | -0.5044 | 0.03 | air | asphere |
| 10 | 1.2814 | 0.27 | 1.65 / 21.4 | element 5, asphere |
| 11 | 0.4594 | 0.44 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.66 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 21.716 | 3.3588E-01 | -6.4134E-02 | -2.5457E-01 | 9.0094E-01 | 4.43E-01 | -1.3572E+00 |
| 2 | 22.66 | 5.9588E-01 | -3.6948E-01 | 8.3602E-01 | -1.401E+01 | 1.2008E+02 | -2.3722E+02 |
| 4 | 6.5121 | 1.1444E-01 | -1.7783E-01 | 8.6413E-01 | -2.2865E+00 | 1.2063E+00 | -5.2525E-01 |
| 5 | 99 | -5.0716E-01 | 5.5747E-01 | -1.8442E+00 | -4.7149E+00 | 2.4472E+00 | 1.2323E-01 |
| 6 | 27.197 | -9.7277E-01 | 6.4272E-01 | -5.5069E+00 | 2.6617E+00 | 3.5406E+01 | -1.2598E+02 |
| 7 | -1.3249 | -2.7864E-01 | -1.4745E-01 | 3.6383E-01 | -2.5231E-01 | -5.3404E-01 | 2.9561E-01 |
| 8 | 30 | 2.6223E-01 | -5.1475E-01 | 5.4782E-01 | -3.6789E-01 | 5.3292E-02 | 4.3336E-02 |
| 9 | -3.7099 | -4.7665E-01 | 4.5787E-01 | -3.9525E-01 | 1.5349E-02 | 1.0871E-01 | 1.0691E-02 |
| 10 | -6.2069 | -2.4964E-01 | 8.6247E-02 | -1.5108E-01 | 4.6258E-02 | -8.0978E-03 | -2.7103E-04 |
| 11 | -4.3337 | -1.4153E-01 | 7.4028E-03 | -8.9717E-04 | 2.5924E-03 | -9.4166E-04 | 8.6877E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.913 | mm | 0.00765 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -23 | mm | 0.184 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 8.07 | mm | 0.0646 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -17.62 | mm | 0.141 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 0.93 | mm | 0.00744 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.27 | mm | 0.0102 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
