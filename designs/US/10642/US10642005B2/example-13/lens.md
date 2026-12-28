# Wide-angle lens, 4 elements, 1 mm, f/3.5

- lens: US10642005B2/example-13
- source: US10642005B2
- example: Example 13, TABLE-US-00013 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 3.5
- half_field_deg: 82.55
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus and optical
apparatus using the same". It has 4 elements and 7 aspheric surfaces. The focal length is 1 mm at
f/3.5, with a half field of 82.55 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 14.35 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 82.55 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.105 | 0.34 | 1.5311 / 56 | element 1 |
| 2 | 1.743 | 1.01 | air | asphere |
| 3 | -8.456 | 0.34 | 1.5311 / 56 | element 2, asphere |
| 4 | 1.051 | 0.32 | air | asphere |
| 5 | 1.349 | 0.99 | 1.585 / 30 | element 3, asphere |
| 6 | -1.214 | 0.06 | air | asphere |
| 7 | infinity | 0.06 | air | stop |
| 8 | infinity | 0.7 | air |  |
| 9 | 1.909 | 0.63 | 1.5311 / 56 | element 4, asphere |
| 10 | -16.821 | 1.02 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | 0 | -3.60965E-02 | 8.42392E-03 |
| 3 | 0 | 9.08146E-02 | -9.01046E-02 |
| 4 | 0 | 2.45973E-01 | 1.06391E-02 |
| 5 | 0 | -2.20568E-01 | -7.39078E-02 |
| 6 | 0 | -2.26284E-02 | 0 |
| 9 | 0 | -2.00902E-01 | -6.10429E-02 |
| 10 | 0 | -8.19537E-03 | -1.96347E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 1.02 | mm | 0.006 | printed | TABLE-US-00013 or the text next to it |
| ih | image height of the chief ray, magnitude | 82.55 deg | 1.11 | mm | 0.0222 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf` (calculated 0.957966): printed BF is the image distance for the finite
  object (14.35); the calculated value is the infinity back focus.
