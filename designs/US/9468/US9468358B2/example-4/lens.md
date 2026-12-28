# Wide-angle lens, 2 elements, 1.008 mm, f/4.04

- lens: US9468358B2/example-4
- source: US9468358B2
- example: Example 4, TABLE-US-00010 in text.md
- type: wide-angle lens
- elements: 2
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.008
- f_number: 4.04
- half_field_deg: 53.6
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Objective lens for an endoscope and
endoscope". It has 2 elements and 3 aspheric surfaces. The focal length is 1.008 mm at f/4.04, with
a half field of 53.6 degrees.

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
- Half field: 53.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.5209 | 1.56864 / 58.62 | element 1 |
| 2 | 0.3892 | 0.34 | air | asphere |
| 3 | infinity | 0.0795 | air | stop |
| 4 | 0.7839 | 0.7653 | 1.53389 / 55.96 | element 2, asphere |
| 5 | -0.7071 | 0.1447 | air | asphere |
| 6 | infinity | 0.7235 | 1.51633 / 64.14 |  |
| 7 | infinity | 0.5722 | air |  |
| 8 | infinity | 1.0129 | 1.51633 / 64.14 |  |
| 9 | infinity | -0.053488 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -2.8203709E-01 | -8.1315719E-03 | -3.6455468E+00 | -3.1698789E+00 | 1.2250494E+01 | -1.2273799E+02 | 2.0650617E+02 |
| 4 | 0 | -1.122236E+00 | 3.1488933E+01 | -4.9575855E+02 | 4.7357288E+03 | -2.2028688E+04 | -1.7348543E+04 | 8.2009226E+05 |
| 5 | -0.68446242 | 7.5408886E-01 | -1.370527E+01 | 1.989168E+02 | -1.3696274E+03 | 4.1806024E+03 | 2.228063E+03 | -5.282977E+04 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|
| 2 | 6.3856719E+02 | -2.5809855E+03 | -6.6479736E+03 | 5.4763754E+04 | -1.1808508E+05 | 8.9963878E+04 |
| 4 | -4.463606E+06 | 9.4871533E+06 | 5.5582718E+06 | -7.113317E+07 | 1.3813977E+08 | -9.2344015E+07 |
| 5 | 1.0873088E+05 | 1.978676E+05 | -1.347147E+06 | 2.7437701E+06 | -2.6764687E+06 | 1.062952E+06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.008 | mm | 0.006 | printed | TABLE-US-00010 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -0.684 | mm | 0.006 | printed | TABLE-US-00010 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.809 | mm | 0.00724 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
