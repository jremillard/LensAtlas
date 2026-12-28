# Wide-angle lens, 9 elements, 3.67 mm, f/2.88

- lens: US9778446B2/example-5
- source: US9778446B2
- example: Example 5, TABLE-US-00017 in text.md
- type: wide-angle lens
- elements: 9
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.67
- f_number: 2.88
- half_field_deg: 53.81
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has
9 elements and 5 aspheric surfaces. The focal length is 3.67 mm at f/2.88, with a half field of
53.81 degrees.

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
- Half field: 53.81 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.8996 | 0.7 | 1.834807 / 42.73 | element 1 |
| 2 | 7.3468 | 2.796 | air |  |
| 3 | 159.9952 | 0.3 | 1.882023 / 37.22 | element 2, asphere |
| 4 | 7.088 | 1.209 | air | asphere |
| 5 | 10.0323 | 1.7 | 1.95906 / 17.47 | element 3 |
| 6 | 27.2238 | 15.684 | air |  |
| 7 | infinity | 0.4 | air | stop |
| 8 | 6.0131 | 2.391 | 1.7433 / 49.33 | element 4, asphere |
| 9 | 38.1236 | 0.1 | air |  |
| 10 | 29.6621 | 1.514 | 1.592824 / 68.63 | element 5 |
| 11 | -31.0623 | 0.4 | 1.72825 / 28.46 | element 6 |
| 12 | 5.9255 | 1.201 | air |  |
| 13 | 6.0183 | 1.7 | 1.497103 / 81.56 | element 7 |
| 14 | -36.3049 | 2.282 | air | asphere |
| 15 | -86.8863 | 0.612 | 1.60342 / 38.03 | element 8 |
| 16 | 14.0511 | 1.917 | air | asphere |
| 17 | 20.5003 | 1.7 | 1.712995 / 53.87 | element 9 |
| 18 | -12.9547 | 4.472 | air |  |
| 19 | infinity | 0.8 | 1.516798 / 64.2 |  |
| 20 | infinity | 0.500989 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0.9999947 | 8.2540534E-04 | 1.9192853E-05 | -3.255255E-06 | -1.7703457E-05 | 3.3663269E-06 | 1.5874259E-07 | -1.8289684E-10 |
| 4 | 0.3066116 | 8.159173E-04 | -4.8462353E-04 | 1.5524588E-04 | -1.0848602E-04 | 1.8579121E-05 | 1.6117182E-06 | -7.1818368E-07 |
| 8 | -0.73580828 | 0 | 2.2521377E-04 | 0 | 1.2748579E-05 | 0 | -2.6052711E-06 | 0 |
| 14 | 0 | 0 | 1.3999361E-03 | 0 | 5.5578828E-05 | 0 | -1.3935968E-05 | 0 |
| 16 | 0 | 0 | 5.3349439E-04 | 0 | 7.2731105E-06 | 0 | -1.2801528E-06 | 0 |

| surface | A10 | A11 | A12 |
|---|---|---|---|
| 3 | -2.0858117E-08 | 2.9424973E-09 | -1.190737E-10 |
| 4 | -4.8246119E-08 | 3.1375005E-08 | -2.7909109E-09 |
| 8 | 4.1531683E-07 | 0 | -2.3790421E-08 |
| 14 | 3.3717259E-06 | 0 | -2.5477049E-07 |
| 16 | 9.1122966E-08 | 0 | -2.2527272E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.67 | mm | 0.0147 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
