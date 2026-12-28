# Wide-angle lens, 4 elements, 1.97 mm, f/2.42

- lens: US12710621B2/embodiment-5
- source: US12710621B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.97
- f_number: 2.42
- half_field_deg: 45.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Photography optical lens assembly,
image capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 1.97 mm at f/2.42, with a half field of 45.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 400 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.121 | air | stop |
| 2 | 0.7307 | 0.295 | 1.497 / 81.6 | element 1, asphere |
| 3 | 1.9327 | 0.068 | air | asphere |
| 4 | infinity | 0.1 | air |  |
| 5 | -3.4446 | 0.145 | 1.669 / 19.5 | element 2, asphere |
| 6 | -4.5936 | 0.138 | air | asphere |
| 7 | -1.4054 | 0.26 | 1.544 / 56 | element 3, asphere |
| 8 | -0.7764 | 0.16 | air | asphere |
| 9 | infinity | 0.47 | air |  |
| 10 | 7.6441 | 0.23 | 1.544 / 56 | element 4, asphere |
| 11 | 0.8067 | 0.399 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -5.58115269E-01 | 3.03997635E+01 | -7.60552541E+02 | 1.08336534E+04 | -8.95697172E+04 | 4.21133504E+05 | -1.02565374E+06 |
| 3 | 0 | -2.46567916E-01 | 1.42805803E+01 | -5.37453966E+02 | 1.0624348E+04 | -1.26279572E+05 | 8.79768008E+05 | -3.31641062E+06 |
| 5 | 0 | -1.39254403E+00 | 2.62038442E+01 | -1.41065691E+03 | 4.09265117E+04 | -7.41873631E+05 | 8.62223448E+06 | -6.40113404E+07 |
| 6 | 0 | -6.11964604E-01 | -4.05531618E+00 | 1.22215973E+02 | -2.64079511E+03 | 4.19539366E+04 | -4.63771717E+05 | 3.51230693E+06 |
| 7 | 0 | -3.56937768E-01 | 5.21562694E+00 | -7.52719987E+01 | 7.3386369E+02 | -4.09440524E+03 | 1.89718086E+04 | -8.11410292E+04 |
| 8 | -1 | -6.6827191E-01 | 1.99303005E+01 | -3.80051486E+02 | 4.56638529E+03 | -3.5493686E+04 | 1.86879828E+05 | -6.76996543E+05 |
| 10 | -1 | -2.14651323E+00 | 5.85349008E+00 | -1.36080081E+01 | 2.59442797E+01 | -3.66886827E+01 | 3.7883494E+01 | -2.85232247E+01 |
| 11 | -1 | -2.33646624E+00 | 6.77615039E+00 | -1.61409196E+01 | 2.84795365E+01 | -3.64050729E+01 | 3.3484707E+01 | -2.19975801E+01 |

| surface | A18 | A20 | A22 | A24 | A26 | A28 |
|---|---|---|---|---|---|---|
| 2 | 9.71127437E+05 | 0 | 0 | 0 | 0 | 0 |
| 3 | 5.20020525E+06 | 0 | 0 | 0 | 0 | 0 |
| 5 | 2.92330165E+08 | -7.44810938E+08 | 8.06172769E+08 | 0 | 0 | 0 |
| 6 | -1.75846475E+07 | 5.49760255E+07 | -9.62059967E+07 | 7.13124287E+07 | 0 | 0 |
| 7 | 2.54110972E+05 | -4.8704265E+05 | 5.03535994E+05 | -2.15234294E+05 | 0 | 0 |
| 8 | 1.69731575E+06 | -2.93543801E+06 | 3.4370936E+06 | -2.60273979E+06 | 1.15079297E+06 | -2.25698645E+05 |
| 10 | 1.54480115E+01 | -5.83426172E+00 | 1.45200808E+00 | -2.13299427E-01 | 1.39764096E-02 | 0 |
| 11 | 1.01633274E+01 | -3.20175428E+00 | 6.470259E-01 | -7.32801484E-02 | 2.94892379E-03 | 1.03793663E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.97 | mm | 0.00788 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.19 | mm | 0.0175 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -21.68 | mm | 0.173 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.78 | mm | 0.0222 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.68 | mm | 0.0134 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
