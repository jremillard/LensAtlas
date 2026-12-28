# Wide-angle lens, 7 elements, 2.595 mm, f/1.6

- lens: US9904014B1/embodiment-4
- source: US9904014B1
- example: Embodiment 4, TABLE-US-00014 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.595
- f_number: 1.6
- half_field_deg: 100
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical image
capturing system". It has 7 elements and 14 aspheric surfaces. The focal length is 2.595 mm at
f/1.6, with a half field of 100 degrees.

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
- Half field: 100 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 321.4308977 | 21 | 1.497 / 81.56 | element 1, asphere |
| 2 | 30.47428025 | 30.268 | air | asphere |
| 3 | 90.26309328 | 9.538 | 2.001 / 29.13 | element 2, asphere |
| 4 | 9.395277256 | 9.062 | air | asphere |
| 5 | -34.70439931 | 21 | 2.002 / 19.32 | element 3, asphere |
| 6 | -21.31088764 | 14.232 | air | asphere |
| 7 | infinity | 0.548 | air | stop |
| 8 | 12.49869625 | 2.689 | 1.592 / 67.02 | element 4, asphere |
| 9 | -10.63133622 | 0.2 | air | asphere |
| 10 | -15.28705691 | 2.341 | 1.661 / 20.4 | element 5, asphere |
| 11 | 12.96928497 | 0.555 | air | asphere |
| 12 | 10.09155631 | 4.122 | 1.544 / 55.96 | element 6, asphere |
| 13 | -11.82446889 | 0.535 | air | asphere |
| 14 | -9.909711633 | 1.745 | 1.661 / 20.4 | element 7, asphere |
| 15 | -14.60810155 | 4.966 | air | asphere |
| 16 | infinity | 1 | 1.517 / 64.2 |  |
| 17 | infinity | 1.017 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.8728647 | 2.658863E-07 | -2.359851E-11 | 1.179863E-15 | -1.12614E-20 |
| 2 | 0 | 4.156391E-06 | 3.008587E-08 | -2.178626E-11 | 9.4462E-28 |
| 3 | 0 | 1.056273E-05 | -1.365533E-08 | 9.300297E-12 | -5.247197E-16 |
| 4 | 0 | -1.509824E-04 | 1.55834E-06 | -4.951255E-09 | -6.343405E-11 |
| 5 | 0 | -8.590287E-05 | 4.245225E-07 | -1.980683E-09 | 5.400693E-12 |
| 6 | 0.3002993 | 1.177802E-05 | 5.812455E-08 | -2.49095E-10 | 1.97996E-13 |
| 8 | -1 | -3.637741E-05 | -4.06519E-06 | 1.210052E-07 | -8.772488E-10 |
| 9 | 0 | 1.059277E-03 | -2.037991E-05 | 3.456524E-07 | -2.91491E-09 |
| 10 | 0 | 9.369986E-04 | -1.094731E-05 | -6.735267E-08 | 1.454E-10 |
| 11 | 0 | 2.446991E-05 | 6.01149E-06 | -2.294688E-07 | 1.270803E-09 |
| 12 | 0 | -2.201359E-04 | -1.61349E-06 | 5.316143E-08 | -8.749138E-10 |
| 13 | 0 | -1.43449E-04 | -1.150827E-06 | 6.257959E-08 | -2.601915E-10 |
| 14 | 0 | 9.910535E-04 | -5.846579E-06 | -5.909459E-10 | 1.232999E-09 |
| 15 | 0.9997298 | 1.224827E-03 | 1.03657E-06 | -2.60475E-07 | 7.488591E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.5946 | mm | 0.0104 | printed | TABLE-US-00014 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -69.234 | mm | 0.554 | printed | TABLE-US-00014 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -11.067 | mm | 0.0885 | printed | TABLE-US-00014 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 30.544 | mm | 0.244 | printed | TABLE-US-00014 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 10.115 | mm | 0.0809 | printed | TABLE-US-00014 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -10.185 | mm | 0.0815 | printed | TABLE-US-00014 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 10.686 | mm | 0.0855 | printed | TABLE-US-00014 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -54.272 | mm | 0.434 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element3` (calculated 30.8779): patent's element focal length is at the 555
  nm reference; the printed index 2.002 is the d-line value.
- **Doubtful value** `f_element5` (calculated -10.2763): patent's element focal length is at the 555
  nm reference; the printed index 1.661 is the d-line value.
