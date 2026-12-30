# Wide-angle lens, 3 elements, 1 mm, f/3.5

- lens: US10488634B2/table-3
- source: US10488634B2
- example: TABLE-US-00003 in text.md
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

- Object at a distance of 15.7 from surface 1.
- Stop: surface 3.
- F-number 3.5 (focal length divided by entrance pupil diameter).
- Half field: 80.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.38 | 1.53110 / 56.00 | element 1 |
| 2 | 0.751 | 0.65 | air | asphere |
| 3 | infinity | 0.07 | air | stop |
| 4 | infinity | 0.06 | air |  |
| 5 | 8.771 | 0.93 | 1.53110 / 56.00 | element 2, asphere |
| 6 | -1.108 | 0.13 | air | asphere |
| 7 | 3.452 | 0.76 | 1.53110 / 56.00 | element 3, asphere |
| 8 | -2.123 | 1.65 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -1.011 | -1.0276E-03 | -2.63864E-02 | -8.9639E-02 |
| 5 | 0 | -6.94543E-02 | 1.24415E-01 | -3.15019E-02 |
| 6 | 0 | -1.84612E-02 | -1.26874E-03 | -1.57134E-03 |
| 7 | 0 | -2.03644E-02 | 3.99257E-02 | -8.67688E-03 |
| 8 | 0 | 1.06729E-01 | 2.53479E-02 | -1.9628E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.00942 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 80.3 deg | 1.22 | mm | 0.0244 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
