# Wide-angle lens, 3 elements, 1 mm, f/3.5

- lens: US10488634B2/table-20
- source: US10488634B2
- example: TABLE-US-00020 in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 3.5
- half_field_deg: 82.25
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus and optical
apparatus using the same". It has 3 elements and 5 aspheric surfaces. The focal length is 1 mm at
f/3.5, with a half field of 82.25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 17.55 from surface 1.
- Stop: surface 3.
- F-number 3.5 (focal length divided by entrance pupil diameter).
- Half field: 82.25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.003 | 0.42 | 1.53110 / 56.00 | element 1 |
| 2 | 0.710 | 0.7 | air | asphere |
| 3 | infinity | 0.08 | air | stop |
| 4 | infinity | 0.07 | air |  |
| 5 | 4.432 | 1.27 | 1.53110 / 56.00 | element 2, asphere |
| 6 | -1.271 | 0.14 | air | asphere |
| 7 | 4.665 | 0.89 | 1.58500 / 30.00 | element 3, asphere |
| 8 | -2.293 | 1.72 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.923 | -8.19834E-03 | -3.28514E-03 | -4.23689E-05 |
| 5 | 0 | 9.79696E-03 | 1.72624E-02 | -8.48186E-01 |
| 6 | 0 | 3.2206E-02 | 6.42515E-06 | -2.41793E-03 |
| 7 | 0 | 4.48063E-03 | 1.83041E-04 | 2.0203E-04 |
| 8 | 0 | 6.04075E-02 | 1.29127E-02 | 4.25864E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.00746 | printed | TABLE-US-00020 or the text next to it |
| ih | image height of the chief ray, magnitude | 82.25 deg | 1.34 | mm | 0.0345 | printed | TABLE-US-00020 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
