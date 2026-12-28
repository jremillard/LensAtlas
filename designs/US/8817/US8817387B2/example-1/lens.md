# Wide-angle lens, 4 elements, 2 mm, f/2.15

- lens: US8817387B2/example-1
- source: US8817387B2
- example: Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2
- f_number: 2.15
- half_field_deg: 76.7
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Optical Logic Inc. from the patent "Imaging lens". It has 4 elements and 6
aspheric surfaces. The focal length is 2 mm at f/2.15, with a half field of 76.7 degrees.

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
- Half field: 76.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.33 | 0.8 | 1.593 / 68.6 | element 1 |
| 2 | 2.15 | 1.5 | air |  |
| 3 | -5.42 | 2 | 1.531 / 56 | element 2, asphere |
| 4 | -2.38 | 0.3 | air | asphere |
| 5 | infinity | 0.05 | air | stop |
| 6 | 3.97 | 1.5 | 1.531 / 56 | element 3, asphere |
| 7 | -1.62 | 0.2 | air | asphere |
| 8 | 9.13 | 0.5 | 1.621 / 24 | element 4, asphere |
| 9 | 1.8 | 1 | air | asphere |
| 10 | infinity | 0.35 | 1.516 / 64.1 |  |
| 11 | infinity | 1.08 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -4.469E-02 | -1.383E-03 | 8.312E-04 | 6.779E-04 |
| 4 | -5 | -4.687E-02 | 1.569E-02 | 0 | 0 |
| 6 | 0 | -2.545E-02 | 3.733E-03 | 4.286E-03 | -1.096E-02 |
| 7 | -0.85 | 2.893E-02 | -1.226E-02 | -5.113E-03 | 2.004E-04 |
| 8 | -0.5 | -1.136E-02 | -1.067E-02 | -6.037E-03 | 0 |
| 9 | -1 | -2.118E-02 | -1.123E-03 | -1.726E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.92 | mm | 0.0314 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 6.53 | mm | 0.0522 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.39 | mm | 0.0191 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.71 | mm | 0.0297 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
