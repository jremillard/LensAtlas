# Wide-angle lens, 4 elements, 0.83 mm, f/2.04

- lens: US11307385B2/embodiment-6
- source: US11307385B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.83
- f_number: 2.04
- half_field_deg: 57
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD from the patent "Optical imaging system, image
capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal length
is 0.83 mm at f/2.04, with a half field of 57 degrees.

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
- Half field: 57.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.33 | 0.401 | 1.545 / 56.1 | element 1, asphere |
| 2 | 8.779 | 0.809 | air | asphere |
| 3 | infinity | 0.023 | air | stop |
| 4 | 1.747 | 0.525 | 1.534 / 55.9 | element 2, asphere |
| 5 | 0.772 | 0.031 | air | asphere |
| 6 | 0.441 | 0.552 | 1.544 / 56 | element 3, asphere |
| 7 | -0.413 | -0.242 | air | asphere |
| 8 | infinity | 0.272 | air |  |
| 9 | -1.328 | 0.28 | 1.66 / 20.4 | element 4, asphere |
| 10 | 0.804 | 0.43 | air | asphere |
| 11 | infinity | 0.21 | 1.517 / 64.2 |  |
| 12 | infinity | 0.163 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -25.505 | 6.2927E-01 | -8.4846E-01 | 9.6605E-01 | -7.4336E-01 | 3.842E-01 | -1.2401E-01 | 1.7331E-02 |
| 2 | 0 | 2.2752E+00 | -7.6931E+00 | 5.4618E+01 | -2.77E+02 | 8.4358E+02 | -1.2921E+03 | 7.4945E+02 |
| 4 | -61.127 | 1.4225E+00 | -4.0685E+01 | 5.4105E+02 | -4.1823E+03 | 1.1595E+04 | 0 | 0 |
| 5 | -11.001 | -6.8097E+00 | 4.2195E+01 | -3.7487E+02 | 2.0156E+03 | -5.5003E+03 | 5.9079E+03 | 0 |
| 6 | -4.7664 | -1.9911E+00 | 1.6678E+01 | -1.7581E+02 | 5.9838E+02 | -6.2276E+02 | 0 | 0 |
| 7 | -7.6787 | -7.6076E-01 | 1.6589E+01 | -2.4839E+02 | 1.3187E+03 | -3.1011E+03 | 2.7782E+03 | 0 |
| 9 | -0.3549 | 2.6451E+00 | -4.6222E+01 | 1.7522E+02 | 9.7687E+01 | -1.9656E+03 | 4.1118E+03 | -2.6282E+03 |
| 10 | -15.14 | -1.0077E+00 | -1.4903E+00 | 2.7141E+01 | -8.7941E+01 | 1.3151E+02 | -9.6328E+01 | 2.7925E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.83 | mm | 0.006 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -2.09 | mm | 0.0167 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.19 | mm | 0.0255 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.51 | mm | 0.006 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -0.72 | mm | 0.006 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
