# Wide-angle lens, 3 elements, 1 mm, f/3.5

- lens: US10488634B2/table-15
- source: US10488634B2
- example: TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 3.5
- half_field_deg: 75.4
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus and optical
apparatus using the same". It has 3 elements and 5 aspheric surfaces. The focal length is 1 mm at
f/3.5, with a half field of 75.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 14.17 from surface 1.
- Stop: surface 3.
- F-number 3.5 (focal length divided by entrance pupil diameter).
- Half field: 75.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -85.849 | 0.34 | 1.53110 / 56.00 | element 1 |
| 2 | 0.768 | 0.54 | air | asphere |
| 3 | infinity | 0.06 | air | stop |
| 4 | infinity | 0.03 | air |  |
| 5 | -56.710 | 0.8 | 1.53110 / 56.00 | element 2, asphere |
| 6 | -0.936 | 0.11 | air | asphere |
| 7 | 19.492 | 0.77 | 1.53110 / 56.00 | element 3, asphere |
| 8 | -1.339 | 1.67 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.444 | -6.70727E-03 | -2.15827E-02 | 2.22762E-02 |
| 5 | 0 | -1.59279E-01 | 4.21967E-02 | 2.65906E+00 |
| 6 | 0 | 1.42793E-01 | -1.15662E-01 | 4.15847E-04 |
| 7 | 0 | 7.26137E-02 | 2.28203E-03 | -9.04117E-04 |
| 8 | 0 | 7.29696E-02 | 8.94791E-02 | 1.12312E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.00707 | printed | TABLE-US-00015 or the text next to it |
| ih | image height of the chief ray, magnitude | 75.4 deg | 1.09 | mm | 0.0218 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
