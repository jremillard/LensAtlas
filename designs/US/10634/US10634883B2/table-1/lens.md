# Wide-angle lens, 3 elements, 1 mm, f/3.5

- lens: US10634883B2/table-1
- source: US10634883B2
- example: TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 3.5
- half_field_deg: 80.35
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus and optical
apparatus using the same". It has 3 elements and 5 aspheric surfaces. The focal length is 1 mm at
f/3.5, with a half field of 80.35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 16.85 from surface 1.
- Stop: surface 3.
- F-number 3.5 (focal length divided by entrance pupil diameter).
- Half field: 80.35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4 | 1.53110 / 56.00 | element 1 |
| 2 | 0.758 | 0.82 | air | asphere |
| 3 | infinity | 0.07 | air | stop |
| 4 | infinity | 0.04 | air |  |
| 5 | 4.718 | 0.98 | 1.53110 / 56.00 | element 2, asphere |
| 6 | -1.070 | 0.13 | air | asphere |
| 7 | -13.493 | 0.72 | 1.53110 / 56.00 | element 3, asphere |
| 8 | -1.516 | 1.79 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -1 | -3.18108E-02 | -2.16343E-02 | 1.94202E-02 |
| 5 | 0 | -9.9744E-02 | 2.34293E-02 | 2.00441E+00 |
| 6 | 0 | 1.62005E-02 | -1.10797E-03 | -9.03699E-04 |
| 7 | 0 | -5.43199E-02 | -6.9639E-03 | -2.32722E-02 |
| 8 | 0 | 8.61221E-02 | 1.24812E-05 | 5.66481E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.00599 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 80.35 deg | 1.32 | mm | 0.0264 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
