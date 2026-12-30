# Wide-angle lens, 3 elements, 1 mm, f/2.8

- lens: US10488634B2/table-4
- source: US10488634B2
- example: TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 2.8
- half_field_deg: 80.3
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus and optical
apparatus using the same". It has 3 elements and 5 aspheric surfaces. The focal length is 1 mm at
f/2.8, with a half field of 80.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 16.82 from surface 1.
- Stop: surface 3.
- F-number 2.8 (focal length divided by entrance pupil diameter).
- Half field: 80.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4 | 1.53110 / 56.00 | element 1 |
| 2 | 0.691 | 0.72 | air | asphere |
| 3 | infinity | 0.07 | air | stop |
| 4 | infinity | 0.04 | air |  |
| 5 | 3.233 | 1.25 | 1.53110 / 56.00 | element 2, asphere |
| 6 | -1.186 | 0.13 | air | asphere |
| 7 | 6.734 | 0.94 | 1.53110 / 56.00 | element 3, asphere |
| 8 | -2.045 | 1.69 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.904 | -2.20887E-03 | -2.23635E-02 | -6.10252E-04 |
| 5 | 0 | -3.67477E-02 | -6.12381E-03 | -7.49955E-02 |
| 6 | 0 | 7.31411E-02 | -1.30999E-03 | 5.26481E-05 |
| 7 | 0 | -1.72412E-03 | 7.57383E-03 | -2.60064E-03 |
| 8 | 0 | 3.86439E-02 | 3.36045E-02 | -6.74212E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.00561 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 80.3 deg | 1.3 | mm | 0.026 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
