# Wide-angle lens, 3 elements, 1 mm, f/3.5

- lens: US10634883B2/table-8
- source: US10634883B2
- example: TABLE-US-00008 in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 3.5
- half_field_deg: 75.4
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus and optical
apparatus using the same". It has 3 elements and 5 aspheric surfaces. The focal length is 1 mm at
f/3.5, with a half field of 75.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 16.33 from surface 1.
- Stop: surface 3.
- F-number 3.5 (focal length divided by entrance pupil diameter).
- Half field: 75.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.224 | 0.39 | 1.53110 / 56.00 | element 1 |
| 2 | 0.700 | 0.68 | air | asphere |
| 3 | infinity | 0.07 | air | stop |
| 4 | infinity | 0.04 | air |  |
| 5 | 4.207 | 0.96 | 1.53110 / 56.00 | element 2, asphere |
| 6 | -1.031 | 0.13 | air | asphere |
| 7 | -13.075 | 0.74 | 1.53110 / 56.00 | element 3, asphere |
| 8 | -1.428 | 1.75 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.93 | -5.92267E-03 | -2.70384E-02 | -3.47984E-02 |
| 5 | 0 | -4.31018E-02 | 3.43452E-04 | 7.75987E-01 |
| 6 | 0 | 8.69759E-02 | -4.34507E-02 | -1.19604E-03 |
| 7 | 0 | -3.83607E-02 | -1.75196E-03 | -1.41748E-02 |
| 8 | 0 | 5.63785E-02 | 4.10383E-02 | 2.34699E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.00591 | printed | TABLE-US-00008 or the text next to it |
| ih | image height of the chief ray, magnitude | 75.4 deg | 1.27 | mm | 0.0254 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
