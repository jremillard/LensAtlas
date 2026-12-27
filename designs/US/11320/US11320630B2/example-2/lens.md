# Infrared lens, 3 elements, 3.791 mm, f/8.09

- lens: US11320630B2/example-2
- source: US11320630B2
- example: Numerical Example 2, TABLE-US-00004 in text.md
- type: infrared lens
- elements: 3
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 3.791
- f_number: 8.09
- half_field_deg: not given
- wavelength_um: 10
- reading: program

## Description

An infrared lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Lens
system, interchangeable lens device, and camera system". It has 3 elements and one aspheric surface.
The focal length is 3.791 mm at f/8.09.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 10 um (assumed, the table does not give one).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.42 | 2.4 | 2.585 / 11.14 | element 1 |
| 2 | 10 | 5.29 | air |  |
| 3 | -73.156 | 2 | 2.585 / 5.16 | element 2 |
| 4 | 66.575 | 6.5 | air | asphere |
| 5 | infinity | 0.38 | air | stop |
| 6 | 16.813 | 6.63 | 2.585 / 6.26 | element 3 |
| 7 | -17.328 | 6.25 | air |  |
| 8 | infinity | 1 | 4.0031 / 4.36 |  |
| 9 | infinity | 1.01 | air | to the image |

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | 0 | 1.88951E-04 | -1E-06 | 4.86328E-08 | -2.80985E-10 | 5E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.79094 | mm | 0.0152 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
