# Camera lens, 7 elements, 17.22 mm, f/2.88

- lens: US10101565B2/example-2
- source: US10101565B2
- example: Example 2, TABLE-US-00004 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17.22
- f_number: 2.88
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 7
elements and 4 aspheric surfaces. The focal length is 17.22 mm at f/2.88, with a half field of 40
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.04682 | 0.799 | 1.65985 / 32.88 | element 1 |
| 2 | 6.51726 | 2.273 | 1.89725 / 40.09 | element 2 |
| 3 | 42.89811 | 1.772 | air |  |
| 4 | infinity | 1.585 | air | stop |
| 5 | -9.22076 | 0.355 | 1.65958 / 32.89 | element 3 |
| 6 | 6.75244 | 2.959 | 1.88791 / 40.87 | element 4 |
| 7 | -10.27358 | 0.849 | air |  |
| 8 | -9.70997 | 1.55 | 1.56867 / 58.5 | element 5, asphere |
| 9 | -15.23656 | 4.346 | air | asphere |
| 10 | -61.35877 | 1.55 | 1.68201 / 31.43 | element 6, asphere |
| 11 | 108.27767 | 0.3 | air | asphere |
| 12 | 35.59856 | 4.32 | 1.54296 / 64.99 | element 7 |
| 13 | -108.10058 | 2 | air |  |
| 14 | infinity | 1.3 | 1.49784 / 54.98 |  |
| 15 | infinity | 0.896 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 8 | -1 | 1.3782299E-03 | -5.2704746E-03 | 3.2562061E-03 | -7.3453167E-04 | -5.315473E-04 | 4.3143664E-04 | -1.0661512E-04 |
| 9 | -1 | 1.6676754E-03 | -3.305791E-03 | 1.2674642E-03 | -1.722793E-05 | -1.8816678E-04 | 5.2122875E-05 | 7.3067644E-06 |
| 10 | -1 | 7.1558711E-03 | -4.4459561E-03 | 6.4303881E-04 | 1.7054825E-04 | -6.8588766E-05 | 8.1708506E-07 | 2.4068874E-06 |
| 11 | -1 | 5.5995896E-03 | -2.4147182E-03 | 1.0046269E-04 | 1.3210911E-04 | -2.6945711E-05 | -1.401778E-06 | 8.5597722E-07 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 8 | -2.6101993E-05 | 3.1014344E-05 | -7.7843494E-06 | -1.7598526E-06 | 1.2282003E-06 | -9.1400111E-08 | -6.0780749E-08 |
| 9 | -5.7435366E-06 | 6.1784788E-07 | 2.4421585E-07 | -7.3846731E-08 | -1.4281926E-09 | 2.9383168E-09 | -1.9017262E-10 |
| 10 | -1.9119689E-07 | -4.5565812E-08 | 5.3556234E-09 | 5.5520932E-10 | -8.1079002E-11 | -4.5666182E-12 | 7.6613099E-13 |
| 11 | -3.0793305E-08 | -1.2220938E-08 | 9.4511872E-10 | 8.3880499E-11 | -9.926694E-12 | -1.6324147E-13 | 4.3910479E-14 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 8 | 1.2422185E-08 | 5.0715494E-10 | -3.267099E-10 | 2.3715117E-11 |
| 9 | -5.539261E-11 | 5.8931351E-12 | 3.9500901E-13 | -5.2537361E-14 |
| 10 | 2.2543952E-14 | -4.1566794E-15 | -5.1407856E-17 | 9.8548274E-18 |
| 11 | -7.0076669E-16 | -6.5763255E-17 | 3.7685905E-18 | -1.0414383E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.22 | mm | 0.0689 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 3.764 | mm | 0.0151 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
