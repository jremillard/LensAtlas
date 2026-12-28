# Wide-angle lens, 4 elements, 0.83 mm, f/2.04

- lens: US11307385B2/embodiment-8
- source: US11307385B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.83
- f_number: 2.04
- half_field_deg: 53.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD from the patent "Optical imaging system, image
capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal length
is 0.83 mm at f/2.04, with a half field of 53.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 400 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 53.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.033 | 0.357 | 1.545 / 56.1 | element 1, asphere |
| 2 | -6.034 | 0.823 | air | asphere |
| 3 | infinity | 0.04 | air | stop |
| 4 | 2.695 | 0.462 | 1.534 / 55.9 | element 2, asphere |
| 5 | 0.896 | 0.041 | air | asphere |
| 6 | 0.459 | 0.594 | 1.544 / 56 | element 3, asphere |
| 7 | -0.426 | -0.235 | air | asphere |
| 8 | infinity | 0.265 | air |  |
| 9 | -1.541 | 0.28 | 1.66 / 20.4 | element 4, asphere |
| 10 | 0.787 | 0.43 | air | asphere |
| 11 | infinity | 0.21 | 1.517 / 64.2 |  |
| 12 | infinity | 0.176 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -14.094 | 7.7376E-01 | -1.216E+00 | 1.5463E+00 | -1.3282E+00 | 7.526E-01 | -2.5451E-01 | 3.6887E-02 |
| 2 | 0 | 2.2282E+00 | -5.5493E+00 | 3.152E+01 | -1.5145E+02 | 4.413E+02 | -6.3509E+02 | 3.42E+02 |
| 4 | 0.14774 | -3.132E-01 | -3.0935E+01 | 5.0202E+02 | -4.2794E+03 | 1.233E+04 | 0 | 0 |
| 5 | -15.544 | -6.8169E+00 | 4.618E+01 | -3.9737E+02 | 2.0791E+03 | -5.6964E+03 | 6.2561E+03 | 0 |
| 6 | -6.0144 | -7.8891E-01 | 4.7488E+00 | -7.8263E+01 | 2.9128E+02 | -3.0811E+02 | 0 | 0 |
| 7 | -7.3779 | 6.4039E-03 | 2.3098E-01 | -8.8467E+01 | 5.727E+02 | -1.4213E+03 | 1.2996E+03 | 0 |
| 9 | 0.078691 | 2.8241E+00 | -4.7676E+01 | 1.9882E+02 | -1.4509E+02 | -9.7214E+02 | 2.3927E+03 | -1.5916E+03 |
| 10 | -14.774 | -5.6449E-01 | -4.313E+00 | 3.4608E+01 | -9.6861E+01 | 1.3429E+02 | -9.277E+01 | 2.5314E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.83 | mm | 0.006 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -2.35 | mm | 0.0188 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.76 | mm | 0.0221 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.53 | mm | 0.006 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -0.75 | mm | 0.006 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
