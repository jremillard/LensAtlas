# Wide-angle lens, 3 elements, 1 mm, f/2.8

- lens: US10634883B2/table-2
- source: US10634883B2
- example: TABLE-US-00002 in text.md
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

- Object at a distance of 16.79 from surface 1.
- Stop: surface 3.
- F-number 2.8 (focal length divided by entrance pupil diameter).
- Half field: 80.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4 | 1.53110 / 56.00 | element 1 |
| 2 | 0.730 | 0.76 | air | asphere |
| 3 | infinity | 0.07 | air | stop |
| 4 | infinity | 0.04 | air |  |
| 5 | 3.063 | 1.19 | 1.53110 / 56.00 | element 2, asphere |
| 6 | -1.128 | 0.13 | air | asphere |
| 7 | -13.446 | 0.81 | 1.53110 / 56.00 | element 3, asphere |
| 8 | -1.535 | 1.75 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.9 | 1.90096E-03 | -5.32265E-03 | -7.15421E-03 |
| 5 | 0 | -5.02587E-02 | 0 | 0 |
| 6 | 0 | 1.11313E-01 | 0 | 0 |
| 7 | 0 | -1.26212E-03 | -7.2347E-04 | -2.92289E-03 |
| 8 | 0 | 3.49049E-02 | 4.52841E-02 | -5.62714E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.00635 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 80.3 deg | 1.31 | mm | 0.0262 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
