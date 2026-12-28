# Miniature camera lens, 6 elements, 5.55 mm, f/1.85

- lens: US10678021B2/example-2
- source: US10678021B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.55
- f_number: 1.85
- half_field_deg: 38.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 5.55 mm at f/1.85, with a half field of 38.9 degrees.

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
- Half field: 38.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.74 | air | stop |
| 2 | 1.8572 | 0.9359 | 1.544 / 55.86 | element 1, asphere |
| 3 | 11.3404 | 0.0734 | air | asphere |
| 4 | 14.5777 | 0.272 | 1.661 / 20.37 | element 2, asphere |
| 5 | 4.2204 | 0.5225 | air | asphere |
| 6 | 39.0415 | 0.3116 | 1.661 / 20.37 | element 3, asphere |
| 7 | 32.9021 | 0.197 | air | asphere |
| 8 | -6.3976 | 0.6783 | 1.535 / 55.66 | element 4, asphere |
| 9 | -3.6048 | 0.6462 | air | asphere |
| 10 | 12.0963 | 0.5529 | 1.661 / 20.37 | element 5, asphere |
| 11 | -216.4456 | 0.258 | air | asphere |
| 12 | 87.1604 | 0.501 | 1.535 / 55.66 | element 6, asphere |
| 13 | 2.406 | 0.2065 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.8163 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -6.342804E-04 | 5.655337E-03 | -4.022756E-03 | 1.82166E-03 | -2.846371E-04 | 6.266105E-05 | -1.876379E-05 |
| 3 | 0 | 2.234428E-02 | -8.53842E-02 | 1.555427E-01 | -1.504253E-01 | 8.180085E-02 | -2.341677E-02 | 2.741503E-03 |
| 4 | 0 | 2.306549E-02 | -5.177875E-02 | 1.003881E-01 | -9.44574E-02 | 4.971829E-02 | -1.335419E-02 | 1.45051E-03 |
| 5 | 0 | 2.963554E-02 | -4.176486E-03 | 2.612834E-02 | -3.889139E-02 | 6.084507E-02 | -4.914423E-02 | 1.649142E-02 |
| 6 | 0 | -4.669113E-02 | -7.192142E-02 | 8.530819E-02 | -4.179403E-02 | -3.349007E-02 | 4.412678E-02 | -1.227326E-02 |
| 7 | 0 | -4.093846E-02 | -7.578732E-02 | 8.769303E-02 | -5.498314E-02 | 1.81501E-02 | -1.807224E-04 | -7.805473E-04 |
| 8 | 0 | -1.82826E-02 | -9.335539E-03 | -3.486233E-02 | 9.957474E-02 | -8.176753E-02 | 3.352026E-02 | -7.581506E-03 |
| 9 | -4.7 | -4.687316E-02 | 2.167643E-02 | -2.858853E-02 | 3.852318E-02 | -2.225627E-02 | 6.689786E-03 | -1.116383E-03 |
| 10 | 0 | -6.569252E-03 | -4.70318E-02 | 1.882355E-02 | -1.137796E-03 | -7.060111E-04 | 1.442286E-05 | 5.237772E-05 |
| 11 | 0 | 5.39808E-02 | -7.841651E-02 | 3.503142E-02 | -8.494981E-03 | 1.260978E-03 | -1.309689E-04 | 1.114399E-05 |
| 12 | 0 | -8.474884E-02 | 2.141104E-02 | -2.663913E-03 | 1.937787E-04 | -7.590533E-06 | 6.645372E-08 | 5.47112E-09 |
| 13 | -12.40285 | -6.36519E-02 | 1.959963E-02 | -2.894987E-03 | -6.218703E-05 | 8.797136E-05 | -1.376079E-05 | 1.038188E-06 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 9.076717E-04 | -4.508993E-05 |
| 9 | 9.860436E-05 | -3.609409E-06 |
| 10 | -9.490414E-06 | 5.011811E-07 |
| 11 | -7.225287E-07 | 2.301853E-08 |
| 12 | -1.113657E-10 | -1.480635E-12 |
| 13 | -3.974873E-08 | 6.182129E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.55 | mm | 0.0222 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.9 deg | 4.6 | mm | 0.092 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
