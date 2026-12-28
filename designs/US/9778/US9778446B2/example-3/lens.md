# Wide-angle lens, 9 elements, 3.67 mm, f/2.88

- lens: US9778446B2/example-3
- source: US9778446B2
- example: Example 3, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 9
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.67
- f_number: 2.88
- half_field_deg: 53.84
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has
9 elements and 7 aspheric surfaces. The focal length is 3.67 mm at f/2.88, with a half field of
53.84 degrees.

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
- Half field: 53.84 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.4367 | 0.7 | 1.754999 / 52.32 | element 1 |
| 2 | 7.0269 | 2.8 | air |  |
| 3 | 48.7918 | 0.3 | 1.882023 / 37.22 | element 2, asphere |
| 4 | 6.882 | 1.5 | air | asphere |
| 5 | 10 | 1.7 | 1.95906 / 17.47 | element 3 |
| 6 | 21.4174 | 15.803 | air |  |
| 7 | infinity | 0.4 | air | stop |
| 8 | 6.0951 | 2.2 | 1.7433 / 49.33 | element 4, asphere |
| 9 | 35.7143 | 0.1 | air |  |
| 10 | 17.701 | 1.81 | 1.592824 / 68.63 | element 5 |
| 11 | -22.3709 | 0.4 | 1.72825 / 28.46 | element 6 |
| 12 | 6.2265 | 0.6 | air |  |
| 13 | 5.5555 | 1.7 | 1.497103 / 81.56 | element 7, asphere |
| 14 | -136.0065 | 0.25 | air | asphere |
| 15 | 450.0996 | 1 | 1.820798 / 42.71 | element 8, asphere |
| 16 | 13.8798 | 2.622 | air | asphere |
| 17 | 37.1149 | 1.993 | 1.693501 / 53.21 | element 9 |
| 18 | -11.7781 | 4.864 | air |  |
| 19 | infinity | 0.8 | 1.516798 / 64.2 |  |
| 20 | infinity | 0.501331 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 3.5066958E-04 | 1.9359941E-04 | 4.9050107E-05 | -2.5325866E-05 | 2.7931493E-06 | -7.0110841E-08 | 7.1526164E-09 |
| 4 | 0 | 3.4858892E-04 | -1.3011271E-04 | 1.5084801E-04 | -8.8857996E-05 | 1.5260193E-05 | 9.6842105E-07 | -6.1879153E-07 |
| 8 | 0 | 0 | -8.5929041E-05 | 0 | -4.5645412E-06 | 0 | 1.1593868E-06 | 0 |
| 13 | 0 | 0 | -5.370597E-04 | 0 | 6.2961265E-06 | 0 | -1.1723697E-05 | 0 |
| 14 | 0 | 0 | 1.6539674E-03 | 0 | 4.8875406E-05 | 0 | -6.8491919E-06 | 0 |
| 15 | 0 | 0 | 3.3863863E-04 | 0 | -2.85961E-05 | 0 | 2.3977615E-06 | 0 |
| 16 | 0 | 0 | 8.4888994E-04 | 0 | -3.9881402E-05 | 0 | 3.960845E-06 | 0 |

| surface | A10 | A11 | A12 |
|---|---|---|---|
| 3 | -1.0803832E-08 | 2.8175603E-09 | -2.1586886E-10 |
| 4 | -6.356632E-08 | 3.7592144E-08 | -3.262588E-09 |
| 8 | -1.7453734E-07 | 0 | 1.1000262E-08 |
| 13 | 1.1464639E-06 | 0 | -1.6790893E-07 |
| 14 | 7.9375254E-07 | 0 | -1.6508704E-07 |
| 15 | 4.0344562E-08 | 0 | -1.7574828E-08 |
| 16 | -8.3558175E-08 | 0 | -1.1836637E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.67 | mm | 0.0147 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
