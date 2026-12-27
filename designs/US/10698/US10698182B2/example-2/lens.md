# Camera lens, 10 elements, 16.535 mm, f/2.88

- lens: US10698182B2/example-2
- source: US10698182B2
- example: Example 2, TABLE-US-00004 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.535
- f_number: 2.88
- half_field_deg: 44
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
10 elements and 4 aspheric surfaces. The focal length is 16.535 mm at f/2.88, with a half field of
44 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.78982 | 1 | 1.70055 / 59.12 | element 1 |
| 2 | 11.49413 | 4.78 | air |  |
| 3 | 87.99133 | 1.8 | 1.5168 / 64.2 | element 2, asphere |
| 4 | 127.44784 | 3.1 | air | asphere |
| 5 | -83.33958 | 1.51 | 1.60916 / 34.71 | element 3 |
| 6 | 14.18537 | 4 | 1.883 / 39.22 | element 4 |
| 7 | -40.84292 | 4.1 | air |  |
| 8 | infinity | 5.4 | air | stop |
| 9 | -16.86724 | 2.98 | 1.84887 / 40.12 | element 5, asphere |
| 10 | -16.80647 | 0.2 | air | asphere |
| 11 | infinity | 5.205 | 1.72273 / 55.36 | element 6 |
| 12 | -10.12451 | 0.78 | 1.7 / 30 | element 7 |
| 13 | -66.2509 | 3.5 | 1.83481 / 42.74 | element 8 |
| 14 | -13.90867 | 2 | air |  |
| 15 | -137.12463 | 0.54 | 1.69895 / 30.13 | element 9 |
| 16 | 22.19462 | 5 | air |  |
| 17 | 87.86217 | 2.5 | 1.5168 / 64.2 | element 10 |
| 18 | infinity | 11.013 | air |  |
| 19 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 20 | infinity | 1.002 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 9.8871022E-04 | -9.5551385E-04 | 3.1248174E-04 | 6.6829288E-05 | -8.5537748E-05 | 2.9274892E-05 | -5.000382E-06 |
| 4 | 0 | -2.3784826E-04 | 3.4257084E-04 | -3.4974885E-04 | 2.1963713E-04 | -8.0476123E-05 | 1.6618873E-05 | -1.482594E-06 |
| 9 | 0 | 2.5097885E-05 | 4.5549795E-05 | -4.8449937E-05 | 3.4250144E-05 | -3.6988438E-06 | -2.633435E-06 | 6.7543381E-07 |
| 10 | 0 | 3.5069803E-04 | -3.9844793E-05 | 8.7805952E-06 | 4.0679517E-05 | -1.0053255E-05 | -2.6096402E-06 | 1.2390054E-06 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | 4.1505483E-07 | -1.3105099E-08 | 2.0750824E-09 | -7.1716391E-10 | 1.1257522E-10 | -1.2463349E-11 | 1.1077022E-12 |
| 4 | -9.29208E-08 | 3.6685658E-08 | -4.466212E-09 | 6.2561634E-10 | -9.9018811E-11 | 7.441052E-12 | 2.041504E-13 |
| 9 | 1.0648255E-07 | -4.8339513E-08 | -9.6627502E-10 | 1.8960518E-09 | -9.1660799E-11 | -3.9885673E-11 | 2.5145545E-12 |
| 10 | 5.5474886E-08 | -7.5807701E-08 | 2.8083332E-09 | 2.6346605E-09 | -2.1010527E-10 | -5.304461E-11 | 5.6145882E-12 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | -6.3812678E-14 | 1.6058146E-15 | 0 | 0 |
| 4 | -6.8044841E-14 | 3.734665E-15 | -6.0110209E-17 | 0 |
| 9 | 4.9531773E-13 | 5.3982902E-14 | -2.4971403E-14 | 1.6664748E-15 |
| 10 | 5.6478238E-13 | -6.84445E-14 | -2.6133314E-15 | 3.3329928E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.535 | mm | 0.0661 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 13.89 | mm | 0.0556 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 15.5422). The patent means something else, or the number was misread.
