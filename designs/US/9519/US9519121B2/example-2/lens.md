# Wide-angle lens, 5 elements, 1.432 mm, f/2.39

- lens: US9519121B2/example-2
- source: US9519121B2
- example: Example 2, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, odd asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.432
- f_number: 2.39
- half_field_deg: 107.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 5 elements and 6 aspheric surfaces. The focal length is 1.432 mm at f/2.39, with a half field of
107.5 degrees.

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
- Half field: 107.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.45367 | 0.82253 | 1.7725 / 49.6 | element 1 |
| 2 | 2.6 | 1.3645 | air |  |
| 3 | -28.48387 | 0.74546 | 1.53391 / 55.89 | element 2, asphere |
| 4 | 0.80053 | 0.50001 | air | asphere |
| 5 | 1.11787 | 1.12792 | 1.61399 / 25.53 | element 3, asphere |
| 6 | 11.03378 | 0.14697 | air | asphere |
| 7 | infinity | 0.06055 | air | stop |
| 8 | 2.04821 | 0.29999 | 1.61399 / 25.53 | element 4, asphere |
| 9 | 0.75 | 1.79999 | 1.53391 / 55.89 | element 5, conic |
| 10 | -1.79076 | 1.77071 | air | asphere |
| 11 | infinity | 0.8 | 1.5168 / 64.2 |  |
| 12 | infinity | 0.04857 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 |
|---|---|---|---|---|---|---|
| 3 | -1 | -1.8693147E-02 | -6.5625976E-03 | -3.1144713E-03 | 2.7267752E-03 | 4.9089476E-04 |
| 4 | -1 | 7.7369539E-02 | -4.9394191E-02 | -5.8130538E-02 | 8.0531925E-02 | -1.2329856E-02 |
| 5 | -1 | 9.3204448E-03 | 6.5227146E-02 | -3.0858975E-02 | 4.8740497E-03 | 3.2680061E-02 |
| 6 | -1 | -1.5671249E-01 | -1.024646E-02 | 1.9606116E-01 | 5.1186714E-02 | -1.106153E-01 |
| 8 | -1 | -2.4892946E-01 | -8.7580422E-02 | -4.0598764E-02 | 1.0092485E+00 | -1.2587601E+00 |
| 9 | -2 | 0 | 0 | 0 | 0 | 0 |
| 10 | -1 | -2.5530602E-02 | 1.1112599E-02 | 2.2834545E-02 | -9.9586217E-03 | -1.4550151E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.432 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
