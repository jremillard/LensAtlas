# Wide-angle lens, 5 elements, 0.952 mm, f/2.1

- lens: US12321037B2/embodiment-4
- source: US12321037B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.952
- f_number: 2.1
- half_field_deg: 92.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by JIANGXI JINGCHAO OPTICAL CO., LTD. from the patent "Optical system, camera
module, and automobile". It has 5 elements and 8 aspheric surfaces. The focal length is 0.952 mm at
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
| 2 | 3.29 | 2.085 | air |  |
| 3 | 16.94 | 0.75 | 1.545 / 56 | element 2, asphere |
| 4 | 1.68 | 1.495 | air | asphere |
| 5 | -50 | 2.8 | 1.661 / 20.37 | element 3, asphere |
| 6 | -4.1 | 2.481 | air | asphere |
| 7 | infinity | 0.5 | air | stop |
| 8 | 2.656 | 1.737 | 1.545 / 56 | element 4, asphere |
| 9 | -1.612 | 0.1 | air | asphere |
| 10 | -1.809 | 1.302 | 1.661 / 20.37 | element 5, asphere |
| 11 | -3.629 | 0.4 | air | asphere |
| 12 | infinity | 0.4 | 1.523 / 55 |  |
| 13 | infinity | 1.075 | air |  |
| 14 | infinity | 0.4 | 1.523 / 55 |  |
| 15 | infinity | 0.125 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 13.5 | -7.16E-04 | -5.95E-04 | 3.74E-05 | -9.64E-07 |
| 4 | -0.696 | -2.47E-02 | 3.41E-04 | -5.06E-04 | 5.02E-05 |
| 5 | 45.1 | -1.33E-02 | 2.19E-03 | -3.59E-04 | 3.33E-05 |
| 6 | -0.0966 | -6.79E-04 | 8.2E-04 | -1.03E-04 | 7.94E-06 |
| 8 | 0 | -3.4E-03 | -6.73E-03 | 0 | 0 |
| 9 | 0 | 1.15E-02 | 2.42E-02 | 0 | 0 |
| 10 | 0.217 | -1.29E-02 | 2.81E-02 | 1.52E-02 | -5.19E-03 |
| 11 | 0 | 1.32E-02 | 4.91E-03 | 2.49E-03 | 5.69E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.952 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.386 | mm | 0.0431 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.474 | mm | 0.0278 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.52 | mm | 0.0522 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.145 | mm | 0.0172 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -7.562 | mm | 0.0605 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- **Doubtful value** `f_element3` (calculated 6.59664): printed 6.52 vs 6.597 from the printed
  table.
- **Doubtful value** `f_element5` (calculated -7.62883): printed -7.562 vs -7.629 from the printed
  table.
