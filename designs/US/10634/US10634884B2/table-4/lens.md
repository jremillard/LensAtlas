# Wide-angle lens, 3 elements, 1.0056 mm, f/4.17

- lens: US10634884B2/table-4
- source: US10634884B2
- example: TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.0056
- f_number: 4.17
- half_field_deg: 76.17
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus and optical
apparatus using the same". It has 3 elements and 3 aspheric surfaces. The focal length is 1.0056 mm
at f/4.17, with a half field of 76.17 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 15.92 from surface 1.
- Stop: surface 5.
- F-number 4.17 (focal length divided by entrance pupil diameter).
- Half field: 76.17 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.230 | 0.47 | 1.53110 / 56.00 | element 1 |
| 2 | 1.094 | 0.9 | air | conic |
| 3 | 2.522 | 1.12 | 1.63600 / 23.90 | element 2, asphere |
| 4 | -26.555 | 0.39 | air | asphere |
| 5 | infinity | 0.07 | air | stop |
| 6 | infinity | 0.06 | air |  |
| 7 | 1.575 | 0.6 | 1.53110 / 56.00 | element 3 |
| 8 | -1.319 | 1.43 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | -0.6 | 0 | 0 |
| 3 | 0 | -6.56108E-02 | -3.06597E-02 |
| 4 | 0 | -3.22162E-02 | 3.35773E-02 |
| 8 | 0 | 1.52816E-01 | 2.73336E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.0056 | mm | 0.00402 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 76.17 deg | 1.21 | mm | 0.0242 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
