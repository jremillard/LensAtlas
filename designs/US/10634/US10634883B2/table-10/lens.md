# Wide-angle lens, 3 elements, 1 mm, f/3.5

- lens: US10634883B2/table-10
- source: US10634883B2
- example: TABLE-US-00010 in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 3.5
- half_field_deg: 80
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus and optical
apparatus using the same". It has 3 elements and 4 aspheric surfaces. The focal length is 1 mm at
f/3.5, with a half field of 80 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 13.94 from surface 1.
- Stop: surface 3.
- F-number 3.5 (focal length divided by entrance pupil diameter).
- Half field: 80 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -8.571 | 0.33 | 1.53110 / 56.00 | element 1 |
| 2 | 0.827 | 0.69 | air | conic |
| 3 | infinity | 0.06 | air | stop |
| 4 | infinity | 0.03 | air |  |
| 5 | 1.896 | 0.85 | 1.53110 / 56.00 | element 2, asphere |
| 6 | -0.903 | 0.11 | air | asphere |
| 7 | -10.596 | 0.44 | 1.53110 / 56.00 | element 3, asphere |
| 8 | -2.258 | 1.52 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | -0.387 | 0 | 0 |
| 5 | 0 | -2.30521E-01 | -4.59098E-02 |
| 6 | 0 | 6.90082E-02 | -1.22032E-01 |
| 7 | 0 | 1.44628E-04 | -2.99859E-02 |
| 8 | 0 | 1.29356E-01 | 9.60613E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.00701 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives 1.09 mm as image height at the edge of the field.
- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
