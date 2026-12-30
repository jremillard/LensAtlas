# Wide-angle lens, 3 elements, 1 mm, f/3

- lens: US10634883B2/table-7
- source: US10634883B2
- example: TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 3
- half_field_deg: 75.55
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus and optical
apparatus using the same". It has 3 elements and 5 aspheric surfaces. The focal length is 1 mm at
f/3, with a half field of 75.55 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 19.78 from surface 1.
- Stop: surface 3.
- F-number 3 (focal length divided by entrance pupil diameter).
- Half field: 75.55 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.48 | 1.53110 / 56.00 | element 1 |
| 2 | 1.105 | 1.58 | air | asphere |
| 3 | infinity | 0.09 | air | stop |
| 4 | infinity | 0.05 | air |  |
| 5 | 3.149 | 0.88 | 1.53110 / 56.00 | element 2, asphere |
| 6 | -1.371 | 0.08 | air | asphere |
| 7 | -7.919 | 0.9 | 1.53110 / 56.00 | element 3, asphere |
| 8 | -1.552 | 1.67 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.503 | -4.48164E-03 | -6.2673E-02 | 3.5032E-03 | -6.74706E-05 |
| 5 | 0 | 1.44732E-02 | -6.22086E-03 | -2.36962E-01 | -1.41656E+00 |
| 6 | 0 | 1.24568E-01 | -3.21802E-02 | -4.24117E-03 | 5.14203E-03 |
| 7 | 0 | 2.60702E-02 | 7.75526E-02 | 1.48074E-02 | 7.32233E-03 |
| 8 | 0 | 7.77282E-02 | 6.22935E-02 | 3.4589E-02 | 4.91676E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.00579 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 75.55 deg | 1.42 | mm | 0.0284 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
