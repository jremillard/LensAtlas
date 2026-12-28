# Telephoto lens, 4 elements, 17.33 mm, f/2.98

- lens: US12436364B2/embodiment-5
- source: US12436364B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: telephoto lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17.33
- f_number: 2.98
- half_field_deg: 9.3
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Imaging system lens assembly, image
capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal length
is 17.33 mm at f/2.98, with a half field of 9.3 degrees.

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
- Half field: 9.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.559 | air | stop |
| 2 | 8.3295 | 1.374 | 1.589 / 61.3 | element 1, asphere |
| 3 | 86.9565 | 0.065 | air | asphere |
| 4 | 4.3814 | 0.833 | 1.544 / 56 | element 2, asphere |
| 5 | 8.0701 | 0.04 | air | asphere |
| 6 | 4.0627 | 0.668 | 1.614 / 25.6 | element 3, asphere |
| 7 | 2.397 | 0.9 | air | asphere |
| 8 | -14.8217 | 0.59 | 1.686 / 18.4 | element 4, asphere |
| 9 | -17.6079 | 0.59 | air | asphere |
| 10 | infinity | 0.352 | air |  |
| 11 | infinity | 12.912 | 1.516 / 64.1 |  |
| 12 | infinity | 0.51 | air |  |
| 13 | infinity | 0.21 | 1.516 / 64.1 |  |
| 14 | infinity | 1.351 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.165731 | 1.058571E-04 | -4.994024E-05 | 2.415494E-06 | 1.30159E-06 | 0 | 0 | 0 |
| 3 | -99 | -1.627241E-03 | 7.958684E-06 | 1.813571E-05 | 2.313963E-06 | -8.423874E-09 | 0 | 0 |
| 4 | -1.88304 | 1.0008E-03 | 1.623365E-03 | -4.909223E-04 | 1.387254E-04 | -3.544254E-05 | 4.936177E-06 | -2.571955E-07 |
| 5 | -4.94381 | -3.854953E-03 | 1.495121E-02 | -1.285786E-02 | 8.138072E-03 | -3.705124E-03 | 1.128636E-03 | -2.223851E-04 |
| 6 | -2.23818 | -4.269422E-03 | 6.963412E-03 | -1.008085E-02 | 7.917298E-03 | -4.064997E-03 | 1.373672E-03 | -2.971793E-04 |
| 7 | 0 | -1.022605E-03 | -1.007366E-02 | 1.2537E-03 | 2.189676E-03 | -2.078876E-03 | 9.687471E-04 | -2.473315E-04 |
| 8 | 0 | 1.828119E-02 | -4.551068E-03 | 6.470735E-04 | 8.038332E-04 | -7.964938E-04 | 3.730757E-04 | -9.559052E-05 |
| 9 | 0 | 1.217684E-02 | -2.370209E-03 | 2.125557E-04 | 5.861008E-04 | -5.104099E-04 | 2.257036E-04 | -5.816519E-05 |

| surface | A18 | A20 | A22 |
|---|---|---|---|
| 2 | 0 | 0 | 0 |
| 3 | 0 | 0 | 0 |
| 4 | 0 | 0 | 0 |
| 5 | 2.717304E-05 | -1.872072E-06 | 5.561505E-08 |
| 6 | 3.935617E-05 | -2.902208E-06 | 9.138561E-08 |
| 7 | 3.236435E-05 | -1.693455E-06 | 0 |
| 8 | 1.267487E-05 | -6.823082E-07 | 0 |
| 9 | 8.122677E-06 | -4.765502E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.33 | mm | 0.0693 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 15.54 | mm | 0.124 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 16.32 | mm | 0.131 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -11.24 | mm | 0.0899 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -149.4 | mm | 1.2 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
