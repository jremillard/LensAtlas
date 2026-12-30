# Wide-angle lens, 3 elements, 1 mm, f/3.5

- lens: US10634883B2/table-11
- source: US10634883B2
- example: TABLE-US-00011 in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 3.5
- half_field_deg: 75.45
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus and optical
apparatus using the same". It has 3 elements and 5 aspheric surfaces. The focal length is 1 mm at
f/3.5, with a half field of 75.45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 15.16 from surface 1.
- Stop: surface 3.
- F-number 3.5 (focal length divided by entrance pupil diameter).
- Half field: 75.45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -24.268 | 0.36 | 1.53110 / 56.00 | element 1 |
| 2 | 0.805 | 0.79 | air | asphere |
| 3 | infinity | 0.07 | air | stop |
| 4 | infinity | 0.04 | air |  |
| 5 | 2.484 | 0.92 | 1.53110 / 56.00 | element 2, asphere |
| 6 | -0.981 | 0.12 | air | asphere |
| 7 | -26.188 | 0.5 | 1.53110 / 56.00 | element 3, asphere |
| 8 | -2.091 | 1.6 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.666 | 1.37171E-03 | -7.84849E-03 | 2.19982E-03 |
| 5 | 0 | -1.17706E-01 | -1.03047E-02 | -3.3445E-01 |
| 6 | 0 | 7.07155E-02 | -9.15658E-02 | -4.11372E-04 |
| 7 | 0 | -2.55251E-02 | 1.41509E-02 | -9.87122E-03 |
| 8 | 0 | 8.91479E-02 | 7.02594E-02 | 4.35219E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.0573 | printed | TABLE-US-00011 or the text next to it |
| ih | image height of the chief ray, magnitude | 75.45 deg | 1.18 | mm | 0.0236 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
