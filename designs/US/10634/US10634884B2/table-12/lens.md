# Wide-angle lens, 3 elements, 1.0063 mm, f/3.84

- lens: US10634884B2/table-12
- source: US10634884B2
- example: TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.0063
- f_number: 3.84
- half_field_deg: 75.84
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus and optical
apparatus using the same". It has 3 elements and 3 aspheric surfaces. The focal length is 1.0063 mm
at f/3.84, with a half field of 75.84 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 15.95 from surface 1.
- Stop: surface 5.
- F-number 3.84 (focal length divided by entrance pupil diameter).
- Half field: 75.84 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.632 | 0.47 | 1.53110 / 56.00 | element 1 |
| 2 | 0.998 | 0.73 | air | conic |
| 3 | 3.086 | 0.77 | 1.61000 / 27.00 | element 2, asphere |
| 4 | -6.004 | 0.15 | air | asphere |
| 5 | infinity | 0.07 | air | stop |
| 6 | infinity | 0.06 | air |  |
| 7 | 1.591 | 0.61 | 1.53110 / 56.00 | element 3 |
| 8 | -1.230 | 1.41 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | -0.6 | 0 | 0 |
| 3 | 0 | -3.05165E-01 | 5.85356E-02 |
| 4 | 0 | -1.81842E-01 | 4.01074E-01 |
| 8 | 0 | 1.69259E-01 | 3.78897E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.0063 | mm | 0.00403 | printed | TABLE-US-00012 or the text next to it |
| ih | image height of the chief ray, magnitude | 75.84 deg | 1.22 | mm | 0.0356 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
