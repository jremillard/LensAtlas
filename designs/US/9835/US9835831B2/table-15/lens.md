# Wide-angle lens, 7 elements, 6.744 mm, f/1.2

- lens: US9835831B2/table-15
- source: US9835831B2
- example: Table 15, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.744
- f_number: 1.2
- half_field_deg: 47.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 7 elements and 14 aspheric surfaces. The focal length is 6.744 mm at
f/1.2, with a half field of 47.5 degrees.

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
- Half field: 47.498 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.41549872 | 3.083 | 1.65 / 21.4 | element 1, asphere |
| 2 | 164.5702173 | 0.051 | air | asphere |
| 3 | 25.05742058 | 1.828 | 1.514 / 56.8 | element 2, asphere |
| 4 | 4.484579084 | 1.422 | air | asphere |
| 5 | 7.747689137 | 4.336 | 1.65 / 21.4 | element 3, asphere |
| 6 | 7.993162782 | 1.838 | air | asphere |
| 7 | infinity | 0.66 | air | stop |
| 8 | -28.36730639 | 5.531 | 1.565 / 58 | element 4, asphere |
| 9 | -7.145672538 | 0.116 | air | asphere |
| 10 | 18.70637432 | 5.689 | 1.565 / 58 | element 5, asphere |
| 11 | -14.96142417 | 1.411 | air | asphere |
| 12 | 14.99356494 | 5.269 | 1.565 / 58 | element 6, asphere |
| 13 | -128.6124653 | 1.108 | air | asphere |
| 14 | -15.50208128 | 0.673 | 1.65 / 21.4 | element 7, asphere |
| 15 | -73.56363056 | 0.7 | air | asphere |
| 16 | infinity | 0.2 | 1.517 / 64.2 |  |
| 17 | infinity | 1.085 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1.516714 | 1.595233E-05 | -4.0194E-10 | -3.42E-12 | -1.6E-13 | 0 | 0 |
| 2 | 33.74432 | 1.684952E-05 | 7.31261E-09 | 7.92E-11 | 4.8E-13 | 0 | 0 |
| 3 | 1.818263 | -3.775903E-05 | 1.329275E-07 | 3.3862E-10 | 6.25E-12 | 3E-14 | 0 |
| 4 | -0.6750988 | -9.580167E-05 | -5.194715E-06 | -9.256678E-08 | -1.4236E-09 | -2.774E-11 | 0 |
| 5 | -0.2849603 | -5.6919E-05 | 9.286641E-07 | 6.189397E-08 | 1.54363E-09 | 2.586E-11 | -4.3E-13 |
| 6 | 3.933454 | 2.051521E-04 | 1.985735E-05 | 2.853734E-07 | -5.527219E-08 | 2.9953E-09 | 9.8731E-10 |
| 8 | 38.60484 | -3.25913E-04 | -7.98144E-06 | -1.012572E-06 | 9.907847E-08 | 7.4246E-09 | -3.5583E-10 |
| 9 | 0.2380207 | -2.839258E-04 | -6.140481E-06 | 2.575404E-08 | 1.171E-10 | -7.053E-11 | -3.27E-12 |
| 10 | -1.960669 | -2.349293E-05 | -2.272014E-08 | 7.8753E-10 | -3.042E-11 | -3.8E-13 | 0 |
| 11 | -2.123206 | 4.885172E-05 | -1.12162E-07 | -3.16588E-09 | -2.164E-11 | -1E-14 | 0 |
| 12 | -4.403179 | -2.214845E-04 | -4.434699E-08 | 5.86292E-09 | 1.3189E-10 | 1.42E-12 | 0 |
| 13 | 33.56474 | -1.475931E-04 | -1.930089E-06 | -1.477393E-08 | -8.832E-11 | 4.38E-12 | 6E-14 |
| 14 | 2.1751 | 9.883455E-05 | 2.233778E-07 | 9.0151E-10 | 6.273E-11 | -1.6E-13 | 7E-14 |
| 15 | 22.96751 | 1.851032E-04 | 7.070317E-07 | -1.216596E-08 | 1.8443E-10 | -6.78E-12 | 2.5E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.7437 | mm | 0.027 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 75.725 | mm | 0.606 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.923 | mm | 0.0874 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 48.146 | mm | 0.385 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 15.401 | mm | 0.123 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 15.622 | mm | 0.125 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 24.011 | mm | 0.192 | printed | TABLE-US-00015 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -30.104 | mm | 0.241 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful values** `f_element1` (calculated 76.3624), `f_element3` (calculated 48.7689),
  `f_element7` (calculated -30.3556): printed focal length is at the 555 nm reference wavelength,
  the indices are d-line values.
- The focus on the axis is not sharp with the printed numbers and F-number. It gets sharp with A12
  of surface 8 a tenth as large, so that term may be misprinted. The table has it as printed.
- **Corrected misprint:** the aspheric term A12 of surface 8 is 7.4246E-09, not 7.4246E-08; the
  power of ten is wrong in the patent. Traced with TrueRay, the light spots from the middle to the
  edge of the field are now 33, 35, 35, 182 micrometers (rms radius); with the printed value they
  are 1262, 1156, 1167, 1218. No other single wrong digit, sign or power of ten in the table does as
  well, and the printed focal lengths don't depend on this value.
