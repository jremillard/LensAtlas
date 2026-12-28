# Wide-angle lens, 9 elements, 3.67 mm, f/2.88

- lens: US9778446B2/example-4
- source: US9778446B2
- example: Example 4, TABLE-US-00013 in text.md
- type: wide-angle lens
- elements: 9
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.67
- f_number: 2.88
- half_field_deg: 53.78
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has
9 elements and 7 aspheric surfaces. The focal length is 3.67 mm at f/2.88, with a half field of
53.78 degrees.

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
- Half field: 53.78 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.3048 | 0.6 | 1.806098 / 40.92 | element 1 |
| 2 | 7.7106 | 2.8 | air |  |
| 3 | 576.9723 | 0.3 | 1.882023 / 37.22 | element 2, asphere |
| 4 | 6.4631 | 1.201 | air | asphere |
| 5 | 10.0568 | 1.7 | 1.95906 / 17.47 | element 3 |
| 6 | 31.9652 | 15.681 | air |  |
| 7 | infinity | 0.4 | air | stop |
| 8 | 5.9856 | 2.2 | 1.7433 / 49.33 | element 4, asphere |
| 9 | 36.0581 | 0.1 | air |  |
| 10 | 37.6079 | 1.81 | 1.592824 / 68.63 | element 5 |
| 11 | -27.0306 | 0.4 | 1.72825 / 28.46 | element 6 |
| 12 | 5.9384 | 1.124 | air |  |
| 13 | 5.858 | 1.655 | 1.497103 / 81.56 | element 7, asphere |
| 14 | -26.2891 | 0.834 | air | asphere |
| 15 | 108.5764 | 0.8 | 1.820798 / 42.71 | element 8, asphere |
| 16 | 16.769 | 2.217 | air | asphere |
| 17 | 40.8633 | 1.7 | 1.691002 / 54.82 | element 9 |
| 18 | -12.5566 | 5.518 | air |  |
| 19 | infinity | 0.8 | 1.516798 / 64.2 |  |
| 20 | infinity | 0.50005 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 4.8799744E-04 | 2.5110353E-05 | 2.0697385E-05 | -2.1429136E-05 | 3.7940461E-06 | -3.8051735E-08 | -3.2595455E-09 |
| 4 | 0 | 4.8157555E-04 | -4.8204751E-04 | 1.3850209E-04 | -9.3613867E-05 | 1.6946569E-05 | 1.0351187E-06 | -6.0944155E-07 |
| 8 | 0 | 0 | -1.9033166E-04 | 0 | -9.0324463E-06 | 0 | 8.6724811E-07 | 0 |
| 13 | 0 | 0 | -1.2692999E-04 | 0 | 9.7823565E-05 | 0 | -1.5340896E-05 | 0 |
| 14 | 0 | 0 | 1.3331035E-03 | 0 | 1.1370387E-04 | 0 | -1.1157298E-05 | 0 |
| 15 | 0 | 0 | 6.142258E-04 | 0 | -2.6956282E-05 | 0 | -2.5835199E-07 | 0 |
| 16 | 0 | 0 | 1.0483846E-03 | 0 | -3.5634155E-05 | 0 | 8.5031345E-07 | 0 |

| surface | A10 | A11 | A12 |
|---|---|---|---|
| 3 | -1.3217457E-08 | 2.3367553E-09 | -1.2292186E-10 |
| 4 | -5.7943464E-08 | 3.3448197E-08 | -2.930753E-09 |
| 8 | -3.35304E-08 | 0 | -1.623316E-09 |
| 13 | 2.5716684E-06 | 0 | -1.557291E-07 |
| 14 | 2.7039391E-06 | 0 | -1.8141152E-07 |
| 15 | 9.947564E-08 | 0 | -4.832787E-09 |
| 16 | 2.6348966E-08 | 0 | -2.9592798E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.67 | mm | 0.0147 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
