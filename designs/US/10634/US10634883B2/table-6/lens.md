# Wide-angle lens, 3 elements, 1 mm, f/3.5

- lens: US10634883B2/table-6
- source: US10634883B2
- example: TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 3.5
- half_field_deg: 81.4
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus and optical
apparatus using the same". It has 3 elements and 5 aspheric surfaces. The focal length is 1 mm at
f/3.5, with a half field of 81.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 19.27 from surface 1.
- Stop: surface 3.
- F-number 3.5 (focal length divided by entrance pupil diameter).
- Half field: 81.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.46 | 1.53110 / 56.00 | element 1 |
| 2 | 1.042 | 1.47 | air | asphere |
| 3 | infinity | 0.08 | air | stop |
| 4 | infinity | 0.05 | air |  |
| 5 | 3.369 | 0.86 | 1.53110 / 56.00 | element 2, asphere |
| 6 | -1.332 | 0.08 | air | asphere |
| 7 | -7.713 | 0.86 | 1.53110 / 56.00 | element 3, asphere |
| 8 | -1.519 | 1.71 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.5 | -9.9655E-03 | -7.20064E-02 | 0 |
| 5 | 0 | 6.10616E-02 | -2.21577E-02 | 0 |
| 6 | 0 | 1.43943E-01 | -5.44014E-02 | 0 |
| 7 | 0 | 1.68945E-02 | 6.34064E-02 | -1.24807E-02 |
| 8 | 0 | 7.23605E-02 | 5.34388E-02 | 3.39609E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.00567 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 81.4 deg | 1.44 | mm | 0.0288 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
