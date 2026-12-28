# Wide-angle lens, 4 elements, 3.3 mm, f/2.8

- lens: US9001439B2/example-5
- source: US9001439B2
- example: Example 5, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.3
- f_number: 2.8
- half_field_deg: 73.35
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Optical Logic Inc. from the patent "Imaging lens". It has 4 elements and 8
aspheric surfaces. The focal length is 3.3 mm at f/2.8, with a half field of 73.35 degrees.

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
- Half field: 73.35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -248.85 | 0.893 | 1.544 / 55.5 | element 1, asphere |
| 2 | 115.367 | 2.814 | air | asphere |
| 3 | -16.119 | 1.155 | 1.636 / 23.9 | element 2, asphere |
| 4 | -8.116 | 0.097 | air | asphere |
| 5 | -63.307 | 1.05 | 1.636 / 23.9 | element 3, asphere |
| 6 | -9.562 | 0.42 | air | asphere |
| 7 | infinity | 0.63 | air | stop |
| 8 | 7.276 | 0.998 | 1.544 / 55.5 | element 4, asphere |
| 9 | -3.238 | 2.741 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -2.576E-04 | 1.094E-05 | -6.006E-08 | -8.51E-10 | 0 |
| 2 | 0 | 4.09E-03 | -6.675E-05 | -8.552E-07 | 2.301E-06 | 6.831E-10 |
| 3 | 0 | 1.67E-03 | -2.059E-04 | 0 | 0 | 0 |
| 4 | 0 | 8.602E-03 | 8.25E-03 | 0 | 0 | 0 |
| 5 | 0 | 1.921E-02 | 1.172E-02 | 0 | 0 | 0 |
| 6 | -42.26 | 1.169E-02 | 2.427E-03 | 0 | 0 | 0 |
| 8 | 0 | -1.509E-02 | 4.174E-03 | 0 | 0 | 0 |
| 9 | 0 | -2.029E-02 | 3.808E-03 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.3 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: conic constants.
