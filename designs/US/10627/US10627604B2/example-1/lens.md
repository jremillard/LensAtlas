# Wide-angle lens, 5 elements, 2.43 mm, f/2.2

- lens: US10627604B2/example-1
- source: US10627604B2
- example: Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.43
- f_number: 2.2
- half_field_deg: 70
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and 6
aspheric surfaces. The focal length is 2.43 mm at f/2.2, with a half field of 70 degrees.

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
| 1 | 14.06 | 0.4 | 1.5348 / 55.7 | element 1, conic |
| 2 | 2.917 | 1.749 | air | conic |
| 3 | 3.934 | 0.4 | 1.5348 / 55.7 | element 2, conic |
| 4 | 3.23 | 1.588 | air | conic |
| 5 | -3.869 | 3.046 | 1.5348 / 55.7 | element 3, asphere |
| 6 | -2.79 | 0.657 | air | asphere |
| 7 | infinity | 1.286 | air | stop |
| 8 | 4.109 | 1.865 | 1.5348 / 55.7 | element 4, asphere |
| 9 | -1.842 | 0.099 | air | asphere |
| 10 | -2.181 | 0.361 | 1.6503 / 21.5 | element 5, asphere |
| 11 | -16.332 | 0.577 | air | asphere |
| 12 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 13 | infinity | 3.189 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.06077 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | -0.3416 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3 | -0.8349 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4 | 0.7373 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 5 | 0 | -6.169E-04 | -2.988E-04 | 1.362E-04 | -8.131E-06 | 0 | 0 | 0 |
| 6 | 0.3644 | 1.125E-02 | 2.431E-03 | -7.189E-04 | 1.287E-04 | 0 | 0 | 0 |
| 8 | 0 | 1.125E-02 | 7.094E-03 | -6.34E-03 | 1.909E-03 | -1.614E-04 | -6.317E-05 | 1.131E-05 |
| 9 | -6.152 | -8.394E-02 | 6.45E-02 | -3.376E-02 | 1.074E-02 | -1.9E-03 | 1.481E-04 | -1.685E-06 |
| 10 | 0 | -2.815E-02 | 4.025E-02 | -1.022E-02 | -8.004E-04 | 1.492E-03 | -3.757E-04 | 3.218E-05 |
| 11 | 0 | -3.249E-02 | 3.221E-02 | -8.012E-03 | 9.924E-04 | 1.974E-05 | 4.342E-05 | -1.2E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.43 | mm | 0.00972 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: stop.
