# Wide-angle lens, 6 elements, 3.327 mm, f/2.28

- lens: US10054791B2/example-8
- source: US10054791B2
- example: Example 8, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.327
- f_number: 2.28
- half_field_deg: 61.6
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 6 elements and 8 aspheric surfaces. The focal length is 3.327 mm at f/2.28, with a half field of
61.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 61.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.3736 | 1.01 | 1.58313 / 59.38 | element 1, asphere |
| 2 | 3.3334 | 2.457 | air | asphere |
| 3 | -14.4586 | 1.961 | 1.8061 / 40.93 | element 2, asphere |
| 4 | -9.7697 | 1.59 | air | asphere |
| 5 | infinity | 0.25 | air | stop |
| 6 | 9.381 | 0.8 | 1.92286 / 18.9 | element 3 |
| 7 | 7.0625 | 2.158 | air |  |
| 8 | 9.0419 | 2.369 | 1.61881 / 63.85 | element 4, asphere |
| 9 | -7.0401 | 0.155 | air | asphere |
| 10 | 7.1408 | 3.526 | 1.58913 / 61.13 | element 5, asphere |
| 11 | -5.4447 | 0.515 | air | asphere |
| 12 | -4.2995 | 0.818 | 1.92286 / 18.9 | element 6 |
| 13 | -26.603 | 3.2364 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.0334726 | -5.8024852E-05 | 1.6956276E-06 | 1.0430474E-07 | 2.4946414E-10 | -3.8427086E-11 | -2.2861582E-12 |
| 2 | -0.01969876 | -2.8189771E-04 | 2.1923822E-05 | -2.7579193E-06 | -1.0524835E-06 | -2.4352323E-08 | 1.2203478E-08 |
| 3 | 3.9801959 | -2.4590119E-05 | -1.472108E-04 | 3.3457329E-05 | -2.5235853E-06 | -4.8215408E-08 | 1.9791472E-08 |
| 4 | -3.9122855 | -1.3544314E-04 | 3.510472E-05 | 7.338716E-06 | -2.1960366E-06 | 1.9110873E-07 | 2.1131665E-08 |
| 8 | -3.3562538 | 3.4502806E-04 | -9.7141826E-05 | -2.5159409E-06 | -1.5338407E-06 | 1.011612E-08 | -1.5851986E-08 |
| 9 | -1.066647527 | -1.0417222E-04 | -5.3439129E-05 | 1.1094541E-07 | -8.0812181E-07 | 1.3572568E-09 | -1.064937E-09 |
| 10 | -0.58947117 | -4.2400364E-05 | -4.4416486E-06 | 7.9193048E-07 | 2.0221549E-08 | 2.4127158E-08 | -5.7014824E-09 |
| 11 | -0.03124255 | 1.7945755E-05 | 1.328057E-05 | 6.4989595E-07 | -4.038978E-08 | 5.84066E-09 | -5.4950473E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.3272 | mm | 0.0133 | printed | TABLE-US-00015 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 3.24 | mm | 0.013 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
