# Wide-angle lens, 3 elements, 1 mm, f/3.5

- lens: US10634883B2/table-12
- source: US10634883B2
- example: TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 3.5
- half_field_deg: 70.45
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus and optical
apparatus using the same". It has 3 elements and 5 aspheric surfaces. The focal length is 1 mm at
f/3.5, with a half field of 70.45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 13.97 from surface 1.
- Stop: surface 3.
- F-number 3.5 (focal length divided by entrance pupil diameter).
- Half field: 70.45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 106.137 | 0.34 | 1.53110 / 56.00 | element 1 |
| 2 | 0.735 | 0.56 | air | asphere |
| 3 | infinity | 0.06 | air | stop |
| 4 | infinity | 0.03 | air |  |
| 5 | -55.915 | 0.79 | 1.53110 / 56.00 | element 2, asphere |
| 6 | -0.919 | 0.11 | air | asphere |
| 7 | -215.906 | 0.72 | 1.53110 / 56.00 | element 3, asphere |
| 8 | -1.313 | 1.72 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.515 | 2.05028E-02 | -2.84892E-02 | -3.5585E-02 |
| 5 | 0 | -1.9673E-01 | -2.38146E-02 | 6.47496E+00 |
| 6 | 0 | 1.38288E-01 | -1.19826E-01 | 1.55294E-03 |
| 7 | 0 | 5.76988E-02 | 6.9037E-02 | -6.26161E-02 |
| 8 | 0 | 7.24342E-02 | 1.02764E-01 | 1.08671E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.00838 | printed | TABLE-US-00012 or the text next to it |
| ih | image height of the chief ray, magnitude | 70.45 deg | 1.09 | mm | 0.0218 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
