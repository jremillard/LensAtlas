# Wide-angle lens, 3 elements, 1 mm, f/2.8

- lens: US10634883B2/table-16
- source: US10634883B2
- example: TABLE-US-00016 in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 2.8
- half_field_deg: 80.35
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus and optical
apparatus using the same". It has 3 elements and 5 aspheric surfaces. The focal length is 1 mm at
f/2.8, with a half field of 80.35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 16.89 from surface 1.
- Stop: surface 3.
- F-number 2.8 (focal length divided by entrance pupil diameter).
- Half field: 80.35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.41 | 1.53110 / 56.00 | element 1 |
| 2 | 0.771 | 0.79 | air | asphere |
| 3 | infinity | 0.07 | air | stop |
| 4 | infinity | 0.04 | air |  |
| 5 | 2.931 | 1.12 | 1.53110 / 56.00 | element 2, asphere |
| 6 | -1.094 | 0.14 | air | asphere |
| 7 | -13.523 | 0.81 | 1.49236 / 57.87 | element 3, asphere |
| 8 | -1.464 | 1.64 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.9 | 2.22496E-03 | 1.20398E-03 | 3.90503E-04 |
| 5 | 0 | -5.32745E-02 | 3.3637E-03 | -8.76008E-02 |
| 6 | 0 | 1.30348E-01 | -1.45837E-03 | -5.80934E-03 |
| 7 | 0 | 1.33336E-02 | -9.08302E-03 | -4.02608E-03 |
| 8 | 0 | 5.73586E-02 | 4.51804E-02 | 2.41578E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.00825 | printed | TABLE-US-00016 or the text next to it |
| ih | image height of the chief ray, magnitude | 80.35 deg | 1.29 | mm | 0.0258 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
