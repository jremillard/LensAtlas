# Wide-angle lens, 3 elements, 1 mm, f/3.5

- lens: US10488634B2/table-18
- source: US10488634B2
- example: TABLE-US-00018 in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 3.5
- half_field_deg: 82.2
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus and optical
apparatus using the same". It has 3 elements and 5 aspheric surfaces. The focal length is 1 mm at
f/3.5, with a half field of 82.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 14.44 from surface 1.
- Stop: surface 3.
- F-number 3.5 (focal length divided by entrance pupil diameter).
- Half field: 82.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.084 | 0.35 | 1.53110 / 56.00 | element 1 |
| 2 | 0.626 | 0.25 | air | asphere |
| 3 | infinity | 0.06 | air | stop |
| 4 | infinity | 0.06 | air |  |
| 5 | 1.967 | 0.82 | 1.53110 / 56.00 | element 2, asphere |
| 6 | -1.017 | 0.12 | air | asphere |
| 7 | 2.745 | 0.65 | 1.53110 / 56.00 | element 3, asphere |
| 8 | -1.870 | 1.4 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.826 | 5.20281E-02 | 1.95533E-02 | 4.53709E-09 |
| 5 | 0 | 1.83732E-02 | -5.82134E-01 | 2.71473E-08 |
| 6 | 0 | 4.0393E-02 | -5.24143E-02 | -2.98486E-07 |
| 7 | 0 | 2.4584E-02 | -2.60973E-02 | -7.47707E-04 |
| 8 | 0 | 1.55028E-01 | 6.45342E-02 | -2.01409E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.00593 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
