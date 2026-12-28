# Wide-angle lens, 5 elements, 2.8 mm, f/2.25

- lens: US10215955B2/embodiment-2
- source: US10215955B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.8
- f_number: 2.25
- half_field_deg: 46
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens system,
imaging apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 2.8 mm at f/2.25, with a half field of 46 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 46.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.563 | 0.35 | 1.545 / 56.1 | element 1, asphere |
| 2 | 3.607 | 0.05 | air | asphere |
| 3 | infinity | 0.226 | air | stop |
| 4 | -4.762 | 0.451 | 1.544 / 56 | element 2, asphere |
| 5 | -1.328 | 0.05 | air | asphere |
| 6 | -4.47 | 0.25 | 1.671 / 19.5 | element 3, asphere |
| 7 | 15.249 | 0.357 | air | asphere |
| 8 | -1.272 | 0.902 | 1.559 / 40.4 | element 4, asphere |
| 9 | -0.526 | 0.035 | air | asphere |
| 10 | 4.142 | 0.409 | 1.607 / 26.6 | element 5, asphere |
| 11 | 0.595 | 0.7 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.359 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 2.2056 | -8.7848E-02 | 8.1522E-02 | -8.1568E-01 | 1.4154E+00 | -1.6167E+00 | 0 | 0 |
| 2 | -41.281 | 8.9206E-02 | -3.9086E-01 | 6.9179E-01 | -2.4861E+00 | 2.5548E+00 | -6.0195E-01 | 0 |
| 4 | 16.945 | -9.5062E-02 | -3.6127E-01 | -1.5223E+00 | 1.3377E+01 | -5.5904E+01 | 8.9817E+01 | -4.9761E+01 |
| 5 | -5 | -3.477E-01 | -8.8415E-01 | 7.6881E+00 | -3.6162E+01 | 8.6153E+01 | -1.0542E+02 | 5.2638E+01 |
| 6 | -66.013 | -5.3902E-01 | 4.3791E-01 | -7.5301E-01 | -1.4769E+00 | 4.3285E+00 | -2.4649E+00 | 0 |
| 7 | -1 | -3.5204E-01 | 3.9203E-01 | -7.1113E-01 | 7.5602E-01 | -3.4397E-01 | 6.6407E-02 | 0 |
| 8 | -1.4317 | -2.4813E-01 | 5.4004E-01 | -1.4327E+00 | 2.5088E+00 | -2.2216E+00 | 9.8525E-01 | -1.7597E-01 |
| 9 | -3.4669 | -4.2148E-01 | 6.3465E-01 | -8.4191E-01 | 6.6496E-01 | -2.5745E-01 | 3.8461E-02 | 0 |
| 10 | 1.2123 | 2.5046E-02 | -1.078E-01 | 6.1203E-02 | -1.7362E-02 | 2.1858E-03 | -7.9037E-05 | 0 |
| 11 | -6.3072 | 2.185E-03 | -3.787E-02 | 2.1651E-02 | -6.6967E-03 | 1.1938E-03 | -1.162E-04 | 4.761E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.8 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.77 | mm | 0.0382 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.23 | mm | 0.0258 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.13 | mm | 0.041 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.12 | mm | 0.00896 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.2 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
