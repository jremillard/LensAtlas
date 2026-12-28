# Miniature camera lens, 6 elements, 5.52 mm, f/2.3

- lens: US10209489B2/example-5
- source: US10209489B2
- example: Example 5, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.52
- f_number: 2.3
- half_field_deg: 35.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 5.52 mm at f/2.3, with a half field of 35.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.789 | 0.737 | 1.5348 / 55.7 | element 1, stop, asphere |
| 2 | -196.637 | 0.022 | air | asphere |
| 3 | 4.496 | 0.208 | 1.6422 / 22.4 | element 2, asphere |
| 4 | 2.155 | 0.437 | air | asphere |
| 5 | -37.9 | 0.577 | 1.5348 / 55.7 | element 3, asphere |
| 6 | -4.448 | 0.265 | air | asphere |
| 7 | -2.063 | 0.274 | 1.5348 / 55.7 | element 4, asphere |
| 8 | -2.31 | 0.749 | air | asphere |
| 9 | -12.374 | 0.668 | 1.6142 / 25.6 | element 5, asphere |
| 10 | -14.58 | 0.318 | air | asphere |
| 11 | -2.624 | 0.6 | 1.5348 / 55.7 | element 6, asphere |
| 12 | -55.094 | 0.1 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.638 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.074E-04 | 6.227E-03 | -7.243E-03 | 4.295E-03 | -2.45E-03 | 1.488E-03 | -2.015E-04 |
| 2 | 0 | -5.467E-02 | 2.17E-01 | -3.653E-01 | 3.9E-01 | -2.641E-01 | 1.079E-01 | -2.066E-02 |
| 3 | 0 | -1.513E-01 | 3.339E-01 | -4.448E-01 | 3.721E-01 | -1.624E-01 | 2.829E-02 | -2.367E-03 |
| 4 | 0 | -9.979E-02 | 1.493E-01 | -1.054E-01 | 2.372E-02 | 6.639E-02 | -5.14E-02 | 8.851E-03 |
| 5 | 0 | -3.557E-02 | -5.265E-03 | -2.762E-02 | 5.05E-02 | -4.326E-02 | 2.497E-02 | -5.558E-03 |
| 6 | 0 | -8.186E-02 | 6.038E-03 | -4.782E-02 | -3.669E-03 | 6.545E-02 | -4.566E-02 | 8.025E-03 |
| 7 | 0 | -4.361E-02 | 1.141E-01 | -1.659E-01 | 1.236E-01 | -3.433E-02 | -1.62E-03 | -6.826E-04 |
| 8 | 0 | 1.575E-02 | 8.503E-02 | -4.292E-02 | 1.436E-02 | -4.702E-03 | 8.206E-04 | 1.732E-05 |
| 9 | 0 | -1.188E-01 | 1.022E-01 | -5.548E-02 | 1.182E-02 | 4.122E-04 | -9.004E-04 | 1.663E-04 |
| 10 | 0 | -1.34E-01 | 8.555E-02 | -2.66E-02 | 2.669E-03 | 4.065E-04 | -1.202E-04 | 8.332E-06 |
| 11 | 0 | -6.785E-02 | 3.889E-02 | -7.508E-03 | 7.403E-04 | -1.123E-05 | -6.447E-06 | 6.128E-07 |
| 12 | 0 | -3.759E-03 | -4.935E-03 | 8.386E-04 | -3.067E-05 | -3.452E-06 | 2.959E-07 | -1.144E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.52 | mm | 0.0221 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.319 | mm | 0.0266 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.679 | mm | 0.0534 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 9.367 | mm | 0.0749 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -58.869 | mm | 0.471 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -150.455 | mm | 1.2 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.172 | mm | 0.0414 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
