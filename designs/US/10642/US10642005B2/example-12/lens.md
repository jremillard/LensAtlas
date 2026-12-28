# Wide-angle lens, 4 elements, 1 mm, f/3.7

- lens: US10642005B2/example-12
- source: US10642005B2
- example: Example 12, TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 3.7
- half_field_deg: 82.7
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus and optical
apparatus using the same". It has 4 elements and 6 aspheric surfaces. The focal length is 1 mm at
f/3.7, with a half field of 82.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 14.43 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 82.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.63 | 0.35 | 1.5311 / 56 | element 1 |
| 2 | 1.461 | 0.97 | air |  |
| 3 | -4.199 | 0.35 | 1.5311 / 56 | element 2, asphere |
| 4 | 2.874 | 0.27 | air | asphere |
| 5 | 1.429 | 0.68 | 1.585 / 30 | element 3, asphere |
| 6 | -1.053 | 0.03 | air | asphere |
| 7 | infinity | 0.06 | air | stop |
| 8 | infinity | 0.52 | air |  |
| 9 | 2.493 | 0.77 | 1.5311 / 56 | element 4, asphere |
| 10 | 5.195 | 0.64 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -3.11948E-02 | -2.52078E-04 | -1.35304E-03 |
| 4 | 0 | 7.3769E-02 | 4.51549E-01 | 6.87041E-02 |
| 5 | 0 | -4.2439E-01 | 0 | 0 |
| 6 | 0 | -5.37916E-02 | -2.29133E-02 | 7.82891E-04 |
| 9 | 0 | -2.31127E-01 | -6.23266E-02 | -5.2798E-02 |
| 10 | 0 | 7.24503E-02 | -2.88971E-01 | 6.82544E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.64 | mm | 0.006 | printed | TABLE-US-00012 or the text next to it |
| ih | image height of the chief ray, magnitude | 82.7 deg | 1.13 | mm | 0.0226 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf` (calculated 0.579333): printed BF is the image distance for the finite
  object (14.43); the calculated value is the infinity back focus.
