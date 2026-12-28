# Miniature camera lens, 4 elements, 2.1 mm, f/2.8

- lens: US8411377B2/table-16
- source: US8411377B2
- example: Table 16, TABLE-US-00016 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.1
- f_number: 2.8
- half_field_deg: 37.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Optical lens assembly for image
photographing". It has 4 elements and 8 aspheric surfaces. The focal length is 2.1 mm at f/2.8, with
a half field of 37.8 degrees.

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
- Half field: 37.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.31873 | 0.389 | 1.535 / 56.3 | element 1, asphere |
| 2 | 2.40692 | 0.167 | air | asphere |
| 3 | infinity | 0.182 | air | stop |
| 4 | 4.545 | 0.426 | 1.535 / 56.3 | element 2, asphere |
| 5 | -3.2608 | 0.14 | air | asphere |
| 6 | -0.85393 | 0.551 | 1.53 / 55.8 | element 3, asphere |
| 7 | -0.47762 | 0.07 | air | asphere |
| 8 | 30.2881 | 0.51 | 1.65 / 21.4 | element 4, asphere |
| 9 | 0.86132 | 0.4 | air | asphere |
| 10 | infinity | 0.2 | 1.517 / 64.2 |  |
| 11 | infinity | 0.313 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -4.86549 | 3.66915E-01 | -8.15332E-01 | 4.59317E+00 | -1.49817E+01 | 2.42373E+01 | -1.75759E+01 |
| 2 | 19.3594 | -7.19486E-02 | -1.24864E-01 | -7.6037E+00 | 2.99935E+01 | -7.04185E+01 | -5.08087E+01 |
| 4 | -1 | -5.08257E-01 | 1.16273E+00 | -1.16183E+01 | 2.66815E+01 | -4.29398E+00 | -3.62207E+02 |
| 5 | -10.9993 | -4.82898E-01 | -2.59194E-01 | 1.51794E+00 | 1.63996E-01 | -1.50903E+01 | 1.82524E+01 |
| 6 | -1.94279 | -8.24593E-01 | 3.99188E+00 | -1.63905E+01 | 5.26147E+01 | -7.47333E+01 | 3.78742E+01 |
| 7 | -2.77937 | -9.28037E-01 | 2.27822E+00 | -4.1798E+00 | 3.76527E+00 | -1.00123E+00 | 1.20351E+00 |
| 8 | 27.9977 | 4.56602E-02 | -4.90615E-01 | 2.52637E-01 | -1.45221E-01 | -6.49306E-02 | 2.11778E-03 |
| 9 | -9.74026 | -1.20888E-01 | 5.25785E-02 | -7.67399E-02 | 4.91384E-02 | -1.53454E-02 | 1.79871E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.1 | mm | 0.051 | printed | TABLE-US-00016 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.85 | mm | 0.0388 | printed | TABLE-US-00016 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.62 | mm | 0.029 | printed | TABLE-US-00016 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.36 | mm | 0.0109 | printed | TABLE-US-00016 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.37 | mm | 0.011 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
