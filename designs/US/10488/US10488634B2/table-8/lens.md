# Wide-angle lens, 3 elements, 1 mm, f/2.8

- lens: US10488634B2/table-8
- source: US10488634B2
- example: TABLE-US-00008 in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 2.8
- half_field_deg: 75.3
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus and optical
apparatus using the same". It has 3 elements and 6 aspheric surfaces. The focal length is 1 mm at
f/2.8, with a half field of 75.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 14.22 from surface 1.
- Stop: surface 3.
- F-number 2.8 (focal length divided by entrance pupil diameter).
- Half field: 75.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.773 | 0.34 | 1.53110 / 56.00 | element 1, asphere |
| 2 | 0.690 | 0.34 | air | asphere |
| 3 | infinity | 0.06 | air | stop |
| 4 | infinity | 0.03 | air |  |
| 5 | 2.744 | 0.87 | 1.53110 / 56.00 | element 2, asphere |
| 6 | -0.948 | 0.34 | air | asphere |
| 7 | 5.693 | 0.88 | 1.53110 / 56.00 | element 3, asphere |
| 8 | -1.335 | 1.21 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -2.31769E-04 | -9.10088E-04 | 0 |
| 2 | -0.605 | 4.61074E-01 | -7.29781E-01 | 5.94058E-01 |
| 5 | 0 | 2.33654E-02 | -4.13962E-04 | 4.00131E-01 |
| 6 | 0 | 1.93326E-01 | 6.50055E-03 | 4.75639E-04 |
| 7 | 0 | 1.11582E-01 | -7.97424E-02 | -1.03218E-03 |
| 8 | 0 | 1.79893E-01 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.0109 | printed | TABLE-US-00008 or the text next to it |
| ih | image height of the chief ray, magnitude | 75.3 deg | 1.15 | mm | 0.023 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
