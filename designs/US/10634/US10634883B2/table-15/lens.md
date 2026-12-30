# Wide-angle lens, 3 elements, 1.01 mm, f/2.8

- lens: US10634883B2/table-15
- source: US10634883B2
- example: TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.01
- f_number: 2.8
- half_field_deg: 80.35
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus and optical
apparatus using the same". It has 3 elements and 5 aspheric surfaces. The focal length is 1.01 mm at
f/2.8, with a half field of 80.35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 16.91 from surface 1.
- Stop: surface 3.
- F-number 2.8 (focal length divided by entrance pupil diameter).
- Half field: 80.35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.41 | 1.53110 / 56.00 | element 1 |
| 2 | 0.776 | 0.8 | air | asphere |
| 3 | infinity | 0.07 | air | stop |
| 4 | infinity | 0.04 | air |  |
| 5 | 2.882 | 1.12 | 1.49236 / 57.87 | element 2, asphere |
| 6 | -1.101 | 0.14 | air | asphere |
| 7 | -13.536 | 0.85 | 1.53110 / 56.00 | element 3, asphere |
| 8 | -1.442 | 1.71 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.9 | -1.44501E-04 | -1.76232E-04 | -1.81688E-04 |
| 5 | 0 | -6.25114E-02 | -3.42311E-03 | -5.99524E-02 |
| 6 | 0 | 1.27754E-01 | -2.04095E-04 | 1.12632E-03 |
| 7 | 0 | 1.46587E-02 | -8.09568E-03 | -1.13369E-03 |
| 8 | 0 | 5.67497E-02 | 4.43781E-02 | 3.74011E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.01 | mm | 0.00563 | printed | TABLE-US-00015 or the text next to it |
| ih | image height of the chief ray, magnitude | 80.35 deg | 1.31 | mm | 0.0262 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
