# Wide-angle lens, 9 elements, 2.426 mm, f/2.3

- lens: US10168511B2/example-2
- source: US10168511B2
- example: Example 2, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 9
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.426
- f_number: 2.3
- half_field_deg: 56
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 9 elements and 6 aspheric surfaces. The focal length is 2.426 mm at f/2.3, with a half field of
56 degrees.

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
- Half field: 56.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 74.82011 | 1.036 | 1.72903 / 54.04 | element 1, asphere |
| 2 | 3.52114 | 3.606 | air | asphere |
| 3 | -8.89167 | 0.676 | 1.59282 / 68.62 | element 2 |
| 4 | 4.00613 | 1.014 | air |  |
| 5 | 6.77182 | 2.254 | 1.7725 / 49.6 | element 3 |
| 6 | -8.41545 | 2.505 | air |  |
| 7 | infinity | 0.225 | air | stop |
| 8 | 9.53269 | 1.02 | 1.59201 / 67.02 | element 4, asphere |
| 9 | -5.17381 | 0.225 | air | asphere |
| 10 | -7.86955 | 0.563 | 1.804 / 46.58 | element 5 |
| 11 | 3.67163 | 2.073 | 1.497 / 81.54 | element 6 |
| 12 | -4.92777 | 0.225 | air |  |
| 13 | 6.66125 | 2.023 | 1.4971 / 81.56 | element 7, asphere |
| 14 | -3.65311 | 0.225 | air | asphere |
| 15 | -5.20957 | 0.563 | 1.804 / 46.58 | element 8 |
| 16 | 5.03328 | 2.073 | 1.497 / 81.54 | element 9 |
| 17 | -6.78211 | 3.359 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 0 | 9.3673939E-03 | -7.3496643E-04 | -6.0120115E-04 | 7.761728E-05 | 1.7215196E-05 | -3.0246227E-06 |
| 2 | -6 | 1.2235998E-03 | 2.597553E-02 | 4.5268034E-03 | -6.3188633E-03 | 1.436146E-04 | 2.1628206E-03 | -8.4580184E-04 |
| 8 | 0 | 1.4190815E-17 | -5.2241993E-03 | -6.2864462E-03 | 6.0054301E-03 | -3.7007447E-03 | -3.7481668E-04 | 2.3416744E-03 |
| 9 | 0 | -2.3959874E-17 | -6.3141649E-03 | 9.3254469E-04 | -3.5897989E-03 | 1.2613214E-03 | 3.3640751E-03 | -4.5547464E-03 |
| 13 | 0 | 0 | -6.654982E-03 | 6.7917107E-03 | -4.0881272E-03 | -1.071124E-03 | 2.3034824E-03 | -7.37103E-04 |
| 14 | 0 | -2.2166974E-17 | -2.1295448E-03 | 5.774647E-03 | -9.1655077E-04 | -4.2006387E-03 | 3.2025322E-03 | -2.8048831E-04 |

| surface | A10 | A11 | A12 |
|---|---|---|---|
| 1 | -1.4471824E-07 | 4.0978013E-08 | -1.2252258E-09 |
| 2 | -7.4333243E-05 | 9.3817075E-05 | -1.3417545E-05 |
| 8 | -2.3902386E-03 | 1.1400636E-03 | -2.3160584E-04 |
| 9 | 1.9861913E-03 | -2.4642376E-04 | -3.355014E-05 |
| 13 | -1.4715524E-04 | 1.223979E-04 | -1.8401055E-05 |
| 14 | -5.3997964E-04 | 2.2325946E-04 | -2.7235253E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.426 | mm | 0.0097 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
