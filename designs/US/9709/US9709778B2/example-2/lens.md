# Wide-angle lens, 9 elements, 5.57 mm, f/2.2

- lens: US9709778B2/example-2
- source: US9709778B2
- example: Example 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.57
- f_number: 2.2
- half_field_deg: 46.8
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 9 elements and 2 aspheric surfaces. The focal length is 5.57
mm at f/2.2, with a half field of 46.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 46.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.0976 | 2.1002 | 1.84661 / 23.78 | element 1 |
| 2 | 3.4845 | 1.5206 | air |  |
| 3 | 17.3747 | 1.7787 | 1.71736 / 29.52 | element 2 |
| 4 | 4.5631 | 1.2618 | air |  |
| 5 | 12.1618 | 2.4443 | 1.92287 / 18.9 | element 3 |
| 6 | -6.2455 | 1.7408 | 1.71736 / 29.52 | element 4 |
| 7 | 10.2513 | 0.3 | air |  |
| 8 | infinity | 0.4 | air | stop |
| 9 | 9.8535 | 2.5307 | 1.51633 / 64.06 | element 5, asphere |
| 10 | -4.6098 | 0.1 | air | asphere |
| 11 | -12.172 | 3.3285 | 1.603 / 65.44 | element 6 |
| 12 | -4.0854 | 1.5824 | 1.7847 / 26.29 | element 7 |
| 13 | -12.9717 | 0.1 | air |  |
| 14 | 21.554 | 3.2754 | 1.603 / 65.44 | element 8 |
| 15 | -5.2287 | 1.6779 | 1.83481 / 42.73 | element 9 |
| 16 | -9.827 | 0.6025 | air |  |
| 17 | infinity | 0.964 | 1.51633 / 64.14 |  |
| 18 | infinity | 8.3715 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 1.3794506 | 2.6747136E-04 | -1.6078283E-06 | -8.5631968E-07 | 7.230168E-08 |
| 10 | -0.34864653 | 4.2601726E-04 | 1.7783762E-05 | -1.1699084E-06 | 1.6188235E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.57 | mm | 0.0223 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 9.61 | mm | 0.0384 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
