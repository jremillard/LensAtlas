# Wide-angle lens, 5 elements, 2.5 mm, f/2.2

- lens: US10627604B2/example-3
- source: US10627604B2
- example: Example 3, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.5
- f_number: 2.2
- half_field_deg: 70
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and 6
aspheric surfaces. The focal length is 2.5 mm at f/2.2, with a half field of 70 degrees.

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
- Half field: 70.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.495 | 0.4 | 1.5348 / 55.7 | element 1, conic |
| 2 | 2.015 | 1.264 | air | conic |
| 3 | 3.309 | 0.4 | 1.5348 / 55.7 | element 2, conic |
| 4 | 2.985 | 1.786 | air | conic |
| 5 | -3.253 | 2.484 | 1.5348 / 55.7 | element 3, asphere |
| 6 | -3.334 | 0.845 | air | asphere |
| 7 | infinity | 0.797 | air | stop |
| 8 | 2.988 | 1.877 | 1.5348 / 55.7 | element 4, asphere |
| 9 | -1.871 | 0.101 | air | asphere |
| 10 | -2.263 | 0.296 | 1.6503 / 21.5 | element 5, asphere |
| 11 | -18.074 | 0.577 | air | asphere |
| 12 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 13 | infinity | 3.238 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.25 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | -0.7692 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3 | -1.586 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4 | 0.8066 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 5 | 0 | 9.108E-03 | -1.602E-03 | 4.841E-04 | -4.204E-05 | 0 | 0 | 0 |
| 6 | 1.334 | 1.235E-02 | 3.296E-03 | -9.036E-04 | 1.823E-04 | 0 | 0 | 0 |
| 8 | 0 | 7.106E-03 | 6.463E-03 | -6.224E-03 | 1.944E-03 | -1.614E-04 | -6.43E-05 | 1.089E-05 |
| 9 | -5.737 | -6.939E-02 | 4.816E-02 | -2.305E-02 | 6.835E-03 | -1.092E-03 | 5.902E-05 | 2.279E-06 |
| 10 | 0 | -2.728E-02 | 4.023E-02 | -1.029E-02 | -7.924E-04 | 1.496E-03 | -3.754E-04 | 3.206E-05 |
| 11 | 0 | -3.015E-02 | 3.905E-02 | -1.265E-02 | 2.561E-03 | 3.141E-05 | -5.638E-05 | 8.108E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.5 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: stop.
