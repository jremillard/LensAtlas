# Wide-angle lens, 5 elements, 0.98 mm, f/2.1

- lens: US12321037B2/embodiment-3
- source: US12321037B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.98
- f_number: 2.1
- half_field_deg: 92.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by JIANGXI JINGCHAO OPTICAL CO., LTD. from the patent "Optical system, camera
module, and automobile". It has 5 elements and 8 aspheric surfaces. The focal length is 0.98 mm at
f/2.1, with a half field of 92.5 degrees.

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
- Half field: 92.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15 | 1.3 | 1.773 / 49.62 | element 1 |
| 2 | 3.348 | 2.589 | air |  |
| 3 | -8.92 | 0.7 | 1.545 / 56 | element 2, asphere |
| 4 | 2.611 | 1.163 | air | asphere |
| 5 | -15.961 | 2.5 | 1.661 / 20.37 | element 3, asphere |
| 6 | -3.36 | 2.101 | air | asphere |
| 7 | infinity | 0.705 | air | stop |
| 8 | 2.678 | 1.728 | 1.545 / 56 | element 4, asphere |
| 9 | -1.682 | 0.124 | air | asphere |
| 10 | -1.529 | 0.772 | 1.661 / 20.37 | element 5, asphere |
| 11 | -2.472 | 0.4 | air | asphere |
| 12 | infinity | 0.4 | 1.523 / 55 |  |
| 13 | infinity | 1 | air |  |
| 14 | infinity | 0.4 | 1.523 / 55 |  |
| 15 | infinity | 0.221 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 4.61E-05 | 7.85E-05 | 0 | 0 |
| 4 | 0 | -2.89E-02 | 1.26E-05 | 0 | 0 |
| 5 | 0 | -1.36E-02 | -1.49E-03 | 5.34E-04 | -3.21E-05 |
| 6 | -0.697 | 1.86E-03 | -2.36E-04 | 6.63E-05 | -6.01E-06 |
| 8 | 0 | 1.31E-03 | 2.39E-03 | 0 | 0 |
| 9 | 0 | 5.55E-02 | 0 | 0 | 0 |
| 10 | 0 | 5.76E-02 | 9.31E-03 | 1.87E-03 | -1.07E-03 |
| 11 | 0 | 3.87E-02 | 6.85E-04 | 6.28E-03 | -1.46E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.98 | mm | 0.006 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.836 | mm | 0.0467 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.619 | mm | 0.029 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.893 | mm | 0.0471 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.199 | mm | 0.0176 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -8.927 | mm | 0.0714 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- **Doubtful value** `f_element3` (calculated 5.96747): printed 5.893 vs 5.967 from the printed
  table.
