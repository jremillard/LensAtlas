# Camera lens, 6 elements, 4.21 mm

- lens: US9176305B2/example-13
- source: US9176305B2
- example: Example 13, TABLE-US-00013 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.21
- f_number: 1.8
- half_field_deg: 30.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM CORPORATION from the patent "Imaging lens and imaging apparatus". It has 6
elements and 4 aspheric surfaces. The focal length is 4.21 mm.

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
- Half field: 30.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.4134 | 1.75 | 1.58913 / 61.1 | element 1 |
| 2 | 3.4432 | 1.5 | air |  |
| 3 | 16.4484 | 2.5 | 1.883 / 40.8 | element 2 |
| 4 | -16.0627 | 0.25 | air |  |
| 5 | infinity | 0.7 | air | stop |
| 6 | -14.0655 | 0.8 | 1.61396 / 25.5 | element 3, asphere |
| 7 | 6.3672 | 0.5 | air | asphere |
| 8 | 23.6949 | 2.9 | 1.58313 / 59.4 | element 4 |
| 9 | -3.877 | 0.15 | air |  |
| 10 | 4.8894 | 3 | 1.53389 / 56 | element 5, asphere |
| 11 | -7.5454 | 1 | air | asphere |
| 12 | -4.8965 | 0.7 | 1.92286 / 18.9 | element 6 |
| 13 | -35 | 1.5 | air |  |
| 14 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 15 | infinity | 1.0753 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 |
|---|---|---|---|---|---|---|---|
| 6 | -1 | 2.9612952E-02 | -8.8421271E-02 | 9.3011686E-02 | -5.8532856E-02 | 1.9853799E-02 | -2.9121871E-03 |
| 7 | -1 | 6.4538103E-03 | -1.9162594E-02 | 6.3765768E-03 | 2.5934278E-03 | -1.8880706E-03 | 3.0815955E-04 |
| 10 | -1 | -1.2166319E-03 | 2.3057442E-03 | -1.355771E-03 | 6.9500661E-04 | -1.6462068E-04 | 2.0356461E-05 |
| 11 | -1 | 7.8113687E-03 | -8.4375912E-03 | 4.9521367E-03 | -1.7197136E-03 | 3.4340257E-04 | -2.657506E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.21 | mm | 0.0168 | printed | TABLE-US-00013 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.23 | mm | 0.0578 | printed | TABLE-US-00013 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 9.55 | mm | 0.0764 | printed | TABLE-US-00013 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.03 | mm | 0.0562 | printed | TABLE-US-00013 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.94 | mm | 0.0475 | printed | TABLE-US-00013 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 6.07 | mm | 0.0486 | printed | TABLE-US-00013 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -6.24 | mm | 0.0499 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
