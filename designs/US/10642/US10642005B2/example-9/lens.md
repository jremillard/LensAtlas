# Wide-angle lens, 4 elements, 1 mm, f/2.8

- lens: US10642005B2/example-9
- source: US10642005B2
- example: Example 9, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 2.8
- half_field_deg: 82.75
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus and optical
apparatus using the same". It has 4 elements and 5 aspheric surfaces. The focal length is 1 mm at
f/2.8, with a half field of 82.75 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 14.05 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 82.75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 113.344 | 0.34 | 1.5311 / 56 | element 1 |
| 2 | 1.334 | 0.98 | air |  |
| 3 | -3.496 | 0.34 | 1.5311 / 56 | element 2, conic |
| 4 | 3.599 | 0.19 | air | asphere |
| 5 | 1.13 | 0.73 | 1.585 / 30 | element 3, asphere |
| 6 | -1.55 | 0.03 | air | asphere |
| 7 | infinity | 0.06 | air | stop |
| 8 | infinity | 0.46 | air |  |
| 9 | 2.04 | 0.95 | 1.5311 / 56 | element 4, asphere |
| 10 | 219.95 | 0.73 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | -23.102 | 0 | 0 | 0 |
| 4 | 30 | -1.5692E-01 | 2.67286E-01 | 0 |
| 5 | 0 | -4.22868E-01 | 0 | 0 |
| 6 | 0 | -1.3033E-01 | 3.96216E-02 | 0 |
| 9 | 0 | -2.64274E-01 | -3.90853E-01 | 0 |
| 10 | 0 | 1.4696E-01 | -3.92625E-01 | 6.59913E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.73 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 82.75 deg | 1.1 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- **Doubtful value** `bf` (calculated 0.669761): printed BF is the image distance for the finite
  object (14.05); the calculated value is the infinity back focus.
