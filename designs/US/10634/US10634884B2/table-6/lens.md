# Wide-angle lens, 3 elements, 1.0061 mm, f/4.1

- lens: US10634884B2/table-6
- source: US10634884B2
- example: TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.0061
- f_number: 4.1
- half_field_deg: 76.98
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus and optical
apparatus using the same". It has 3 elements and 3 aspheric surfaces. The focal length is 1.0061 mm
at f/4.1, with a half field of 76.98 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 15.96 from surface 1.
- Stop: surface 5.
- F-number 4.1 (focal length divided by entrance pupil diameter).
- Half field: 76.98 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.373 | 0.47 | 1.53110 / 56.00 | element 1 |
| 2 | 0.967 | 0.69 | air | conic |
| 3 | 2.629 | 0.93 | 1.63600 / 23.90 | element 2, asphere |
| 4 | -25.439 | 0.06 | air | asphere |
| 5 | infinity | 0.07 | air | stop |
| 6 | infinity | 0.06 | air |  |
| 7 | 1.397 | 0.61 | 1.53110 / 56.00 | element 3 |
| 8 | -1.235 | 1.42 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | -0.6 | 0 | 0 |
| 3 | 0 | -2.4905E-01 | 2.33065E-02 |
| 4 | 0 | -4.78113E-02 | -1.5048E+00 |
| 8 | 0 | 1.9067E-01 | 5.81133E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.0061 | mm | 0.00402 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 76.98 deg | 1.22 | mm | 0.0244 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
