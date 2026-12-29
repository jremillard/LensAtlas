# Wide-angle lens, 17 elements, 1 mm, f/2.4

- lens: US9557537B2/example-8
- source: US9557537B2
- example: Example 8, TABLE-US-00022 in text.md
- type: wide-angle lens
- elements: 17
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.4
- half_field_deg: 49.7
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Zoom lens for projection and
projection-type display apparatus". It has 17 elements and 2 aspheric surfaces. The focal length is
1 mm at f/2.4, with a half field of 49.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 49.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.2267 | 0.6104 | 1.491 / 57.58 | element 1, asphere |
| 2 | -36.5778 | 0.4517 | air | asphere |
| 3 | 5.3582 | 0.2615 | 1.744 / 44.78 | element 2 |
| 4 | 2.7214 | 1.5321 | air |  |
| 5 | -17.3513 | 0.3488 | 1.7725 / 49.6 | element 3 |
| 6 | 3.8361 | 1.93 | air |  |
| 7 | 13.3756 | 0.3489 | 1.744 / 44.78 | element 4 |
| 8 | 4.7802 | 0.8862 | air |  |
| 9 | 8.1403 | 0.3558 | 1.51742 / 52.43 | element 5 |
| 10 | 26.9236 | 1.7249 | air |  |
| 11 | 16.3891 | 0.6305 | 1.69895 / 30.13 | element 6 |
| 12 | -11.3164 | 1.2532 | air |  |
| 13 | 7.2775 | 0.9414 | 1.51633 / 64.14 | element 7 |
| 14 | -6.6917 | 0.2439 | air |  |
| 15 | -6.3449 | 0.218 | 1.618 / 63.33 | element 8 |
| 16 | 2.9047 | 0.821 | 1.51742 / 52.43 | element 9 |
| 17 | -6890.5782 | 2.5743 | air |  |
| 18 | 6.0517 | 0.3489 | 1.80518 / 25.42 | element 10 |
| 19 | 3.4371 | 0.6839 | 1.48749 / 70.23 | element 11 |
| 20 | -5.5529 | 0.0429 | air |  |
| 21 | 4.3158 | 0.2179 | 1.51633 / 64.14 | element 12 |
| 22 | 10.6146 | 0.3959 | air |  |
| 23 | -3.502 | 0.3053 | 1.7725 / 49.6 | element 13 |
| 24 | 2.2112 | 0.0585 | air |  |
| 25 | 2.8183 | 0.4326 | 1.51633 / 64.14 | element 14 |
| 26 | -19.6823 | 0.0496 | air |  |
| 27 | 2.4723 | 0.711 | 1.48749 / 70.23 | element 15 |
| 28 | -3.0065 | 0.0261 | air |  |
| 29 | 5.8387 | 0.218 | 1.7725 / 49.6 | element 16 |
| 30 | 1.5274 | 0.0131 | air |  |
| 31 | 1.5669 | 0.6247 | 1.48749 / 70.23 | element 17 |
| 32 | -8.7192 | 3.7235 | air |  |
| 33 | infinity | 0.2616 | 1.50847 / 61.19 |  |
| 34 | infinity | -0.008227 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.2 | 2.7608E-02 | 2.21607E-02 | -9.46935E-03 | 7.06169E-04 | 2.22997E-04 | -1.60961E-05 | -5.86617E-06 |
| 2 | -3.79783 | 3.07921E-02 | 1.382E-02 | -3.57656E-03 | -6.38538E-04 | -2.48566E-04 | 9.61162E-05 | 2.36668E-05 |

| surface | A10 | A11 | A12 | A13 |
|---|---|---|---|---|
| 1 | 2.00226E-07 | 1.09223E-07 | 6.57437E-09 | -2.15882E-09 |
| 2 | -1.22441E-07 | -1.31341E-06 | -4.18613E-07 | 9.86612E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00022 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 3.897 | mm | 0.0156 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
