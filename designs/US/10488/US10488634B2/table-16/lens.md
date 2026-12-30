# Wide-angle lens, 3 elements, 1 mm, f/3.5

- lens: US10488634B2/table-16
- source: US10488634B2
- example: TABLE-US-00016 in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 3.5
- half_field_deg: 80.3
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus and optical
apparatus using the same". It has 3 elements and 5 aspheric surfaces. The focal length is 1 mm at
f/3.5, with a half field of 80.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 14.21 from surface 1.
- Stop: surface 3.
- F-number 3.5 (focal length divided by entrance pupil diameter).
- Half field: 80.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -24.426 | 0.34 | 1.53110 / 56.00 | element 1 |
| 2 | 0.776 | 0.53 | air | asphere |
| 3 | infinity | 0.06 | air | stop |
| 4 | infinity | 0.03 | air |  |
| 5 | 14.175 | 0.81 | 1.53110 / 56.00 | element 2, asphere |
| 6 | -0.942 | 0.11 | air | asphere |
| 7 | 19.915 | 0.73 | 1.53110 / 56.00 | element 3, asphere |
| 8 | -1.388 | 1.63 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.399 | 2.09264E-03 | 5.63172E-03 | -2.45116E-03 |
| 5 | 0 | -1.33871E-01 | 4.5E-02 | 2.75656E-01 |
| 6 | 0 | 1.43892E-01 | -1.21511E-01 | -8.19243E-04 |
| 7 | 0 | 6.7587E-02 | 1.56701E-02 | -7.44527E-03 |
| 8 | 0 | 6.49817E-02 | 1.10988E-01 | 5.62279E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.00639 | printed | TABLE-US-00016 or the text next to it |
| ih | image height of the chief ray, magnitude | 80.3 deg | 1.09 | mm | 0.0218 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
