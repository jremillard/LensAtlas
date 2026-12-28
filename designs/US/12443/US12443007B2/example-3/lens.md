# Wide-angle lens, 11 elements, 9.273 mm, f/2.88

- lens: US12443007B2/example-3
- source: US12443007B2
- example: Example 3, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 11
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.273
- f_number: 2.88
- half_field_deg: 59.4
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 11 elements and 6 aspheric surfaces. The focal length is 9.273 mm at f/2.88, with a half field
of 59.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 59.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.04646 | 1 | 1.883 / 40.76 | element 1 |
| 2 | 13.15783 | 2.559 | air |  |
| 3 | 31.83904 | 2 | 1.58313 / 59.38 | element 2, asphere |
| 4 | 9.97237 | 4.962 | air | asphere |
| 5 | 31.76571 | 1 | 1.497 / 81.54 | element 3 |
| 6 | 9.75554 | 5.843 | air |  |
| 7 | -21.62845 | 1.543 | 1.68948 / 31.02 | element 4, asphere |
| 8 | -17.14356 | 1.5 | air | asphere |
| 9 | 34.59414 | 4.629 | 1.51742 / 52.43 | element 5 |
| 10 | 12.27041 | 5.097 | 1.48749 / 70.24 | element 6 |
| 11 | -14.42203 | 1.572 | air |  |
| 12 | infinity | 8.937 | air | stop |
| 13 | 32.89857 | 2 | 1.883 / 40.76 | element 7 |
| 14 | 10.86005 | 2.43 | 1.66382 / 27.35 | element 8 |
| 15 | 30.83061 | 0.1 | air |  |
| 16 | 15.92646 | 3.813 | 1.4971 / 81.56 | element 9, asphere |
| 17 | -33.90404 | 0.1 | air | asphere |
| 18 | 28.30507 | 1 | 1.92119 / 23.96 | element 10 |
| 19 | 10.20984 | 5.68 | 1.497 / 81.54 | element 11 |
| 20 | -47.22514 | 11.906 | air |  |
| 21 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 22 | infinity | 2.386 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 2.9903819E-04 | -1.4083778E-05 | -1.2770152E-06 | 7.1766822E-08 | 6.9802344E-09 | -6.2210845E-11 | -3.674186E-11 |
| 4 | 0 | 2.893905E-04 | -3.121056E-06 | -3.1473533E-06 | 2.918794E-07 | -1.636254E-08 | 7.4726634E-10 | 7.6230249E-11 |
| 7 | 0 | -1.8614883E-04 | 0 | 1.3493076E-06 | 0 | 7.1095847E-09 | 0 | -2.6240897E-10 |
| 8 | 0 | -1.2821806E-04 | 0 | 1.3201336E-06 | 0 | -3.2913636E-09 | 0 | -1.3177004E-10 |
| 16 | 0 | 2.5425175E-05 | 0 | -1.4845341E-07 | 0 | 2.4701372E-09 | 0 | -3.5731229E-11 |
| 17 | 0 | 6.6694127E-05 | 0 | -1.7974378E-07 | 0 | 7.2336736E-10 | 0 | -3.5616886E-11 |

| surface | A11 | A12 |
|---|---|---|
| 3 | 8.4409839E-13 | 3.8980255E-14 |
| 4 | -1.3385784E-11 | 1.9798736E-12 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 16 | 0 | 0 |
| 17 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.273 | mm | 0.0371 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 16.171 | mm | 0.0647 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
