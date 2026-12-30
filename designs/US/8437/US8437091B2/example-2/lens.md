# Wide-angle lens, 3 elements, 0.5 mm, f/5

- lens: US8437091B2/example-2
- source: US8437091B2
- example: Example 2, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.5
- f_number: 5
- half_field_deg: 69.6
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Wide viewing angle optical lens
assembly". It has 3 elements and 6 aspheric surfaces. The focal length is 0.5 mm at f/5, with a half
field of 69.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number 5 (focal length divided by entrance pupil diameter).
- Half field: 69.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.823420 | 0.3 | 1.544 / 55.9 | element 1, asphere |
| 2 | 0.164750 | 0.276 | air | asphere |
| 3 | 0.363560 | 0.344 | 1.634 / 23.8 | element 2, asphere |
| 4 | 2.159110 | 0.026 | air | asphere |
| 5 | infinity | 0.151 | air | stop |
| 6 | 1.489520 | 0.491 | 1.514 / 56.8 | element 3, asphere |
| 7 | -0.422660 | 0.2 | air | asphere |
| 8 | infinity | 0.3 | 1.517 / 64.2 | filter or cover glass |
| 9 | infinity | 0.221 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -8.15433 | -7.33094E-01 | 7.83379E-01 | 4.94383E-02 | -3.14264E-01 |
| 2 | -1.36827 | 1.01951E+01 | 1.36366E+01 | -6.66103E+02 | 3.06923E+03 |
| 3 | -0.54919 | 3.7659E+00 | -3.09376E+01 | 7.82579E+02 | -7.11208E+03 |
| 4 | -1 | 1.91646E+00 | 4.87924E+02 | -6.05374E+04 | 1.93394E+06 |
| 6 | -0.00118851 | -6.7218E-01 | -1.72455E+01 | 2.1462E+02 | -7.3063E+02 |
| 7 | -5.49285 | -5.61596E+00 | 4.47699E+01 | -2.2098E+02 | 4.20899E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.5 | mm | 0.00812 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
