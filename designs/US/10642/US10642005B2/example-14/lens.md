# Wide-angle lens, 4 elements, 1 mm, f/4.5

- lens: US10642005B2/example-14
- source: US10642005B2
- example: Example 14, TABLE-US-00014 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 4.5
- half_field_deg: 82.6
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus and optical
apparatus using the same". It has 4 elements and 6 aspheric surfaces. The focal length is 1 mm at
f/4.5, with a half field of 82.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 14.52 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 82.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.115 | 0.35 | 1.5311 / 56 | element 1 |
| 2 | 1.284 | 0.83 | air |  |
| 3 | -6.99 | 0.35 | 1.5311 / 56 | element 2, asphere |
| 4 | 0.761 | 0.13 | air | asphere |
| 5 | 0.796 | 0.58 | 1.585 / 30 | element 3, asphere |
| 6 | -1.084 | 0.03 | air | asphere |
| 7 | infinity | 0.06 | air | stop |
| 8 | infinity | 0.69 | air |  |
| 9 | 1.6 | 0.67 | 1.5311 / 56 | element 4, asphere |
| 10 | 26.283 | 0.76 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -1.43376E-01 | -5.80962E-02 | -1.71168E-04 |
| 4 | 0 | 2.81041E-01 | -2.49472E-02 | 6.07988E-03 |
| 5 | 0 | -1.74806E-01 | -2.07877E-02 | -3.00909E-03 |
| 6 | 0 | 1.41013E-01 | 4.86899E-03 | -2.48119E-03 |
| 9 | 0 | -2.32522E-01 | 2.90456E-03 | -8.06557E-05 |
| 10 | 0 | -4.34499E-03 | -1.62862E-01 | 2.32962E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00014 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.76 | mm | 0.006 | printed | TABLE-US-00014 or the text next to it |
| ih | image height of the chief ray, magnitude | 82.6 deg | 1.14 | mm | 0.0228 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf` (calculated 0.706466): printed BF is the image distance for the finite
  object (14.52); the calculated value is the infinity back focus.
