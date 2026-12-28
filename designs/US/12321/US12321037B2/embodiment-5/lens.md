# Wide-angle lens, 5 elements, 0.96 mm, f/2.1

- lens: US12321037B2/embodiment-5
- source: US12321037B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.96
- f_number: 2.1
- half_field_deg: 92.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by JIANGXI JINGCHAO OPTICAL CO., LTD. from the patent "Optical system, camera
module, and automobile". It has 5 elements and 8 aspheric surfaces. The focal length is 0.96 mm at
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
| 1 | 18 | 1.25 | 1.773 / 49.62 | element 1 |
| 2 | 3.285 | 2.003 | air |  |
| 3 | 13.31 | 0.75 | 1.545 / 56 | element 2, asphere |
| 4 | 1.662 | 1.465 | air | asphere |
| 5 | -50 | 2.8 | 1.661 / 20.37 | element 3, asphere |
| 6 | -4.17 | 2.462 | air | asphere |
| 7 | infinity | 0.5 | air | stop |
| 8 | 3.11 | 1.804 | 1.589 / 61.15 | element 4, asphere |
| 9 | -1.638 | 0.1 | air | asphere |
| 10 | -1.873 | 1.365 | 1.661 / 20.37 | element 5, asphere |
| 11 | -3.905 | 0.4 | air | asphere |
| 12 | infinity | 0.4 | 1.523 / 55 |  |
| 13 | infinity | 1.075 | air |  |
| 14 | infinity | 0.4 | 1.523 / 55 |  |
| 15 | infinity | 0.125 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 10.8 | -1.2E-03 | -5.74E-04 | 3.82E-05 | -1.11E-06 |
| 4 | -0.687 | -2.39E-02 | 3.47E-04 | -5.19E-04 | 4.64E-05 |
| 5 | 99.9 | -1.33E-02 | 2.15E-03 | -3.67E-04 | 3.15E-05 |
| 6 | -0.0143 | -1.06E-03 | 8.34E-04 | -1.1E-04 | 7.82E-06 |
| 8 | 0 | -6.27E-03 | -7.86E-03 | 0 | 0 |
| 9 | 0 | 8.93E-03 | 2.29E-02 | 0 | 0 |
| 10 | 0.167 | -1.25E-02 | 2.74E-02 | 1.39E-02 | -4.95E-03 |
| 11 | 0 | 1.19E-02 | 3.81E-03 | 2.37E-03 | 4.62E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.96 | mm | 0.006 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.376 | mm | 0.043 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.557 | mm | 0.0285 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.643 | mm | 0.0531 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.112 | mm | 0.0169 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -7.372 | mm | 0.059 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- **Doubtful value** `f_element3` (calculated 6.71927): printed 6.643 vs 6.719 from the printed
  table.
- **Doubtful value** `f_element5` (calculated -7.43229): printed -7.372 vs -7.432 from the printed
  table.
