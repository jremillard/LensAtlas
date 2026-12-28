# Wide-angle lens, 4 elements, 1 mm, f/3.7

- lens: US10642005B2/example-10
- source: US10642005B2
- example: Example 10, TABLE-US-00010 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 3.7
- half_field_deg: 82.75
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus and optical
apparatus using the same". It has 4 elements and 7 aspheric surfaces. The focal length is 1 mm at
f/3.7, with a half field of 82.75 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 14.36 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 82.75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 115.812 | 0.35 | 1.5311 / 56 | element 1 |
| 2 | 1.324 | 1.04 | air | asphere |
| 3 | -2.011 | 0.35 | 1.5311 / 56 | element 2, asphere |
| 4 | -16.01 | 0.22 | air | asphere |
| 5 | 1.095 | 0.69 | 1.585 / 30 | element 3, asphere |
| 6 | -2.184 | 0.03 | air | asphere |
| 7 | infinity | 0.06 | air | stop |
| 8 | infinity | 0.42 | air |  |
| 9 | 2.085 | 0.97 | 1.5311 / 56 | element 4, asphere |
| 10 | -50.646 | 0.74 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -1.30262E-02 | -5.67154E-03 | -8.46271E-04 |
| 3 | -11.257 | 3.98509E-03 | -7.08884E-03 | -4.49387E-02 |
| 4 | 0 | 5.33704E-02 | 6.02235E-02 | 2.67858E-02 |
| 5 | 0 | -3.42506E-01 | -8.29827E-02 | -2.8705E-02 |
| 6 | 0 | -1.75043E-01 | -2.00184E-02 | -4.57555E-05 |
| 9 | 0 | -4.12047E-01 | -1.54248E-01 | -4.95521E-02 |
| 10 | 0 | 9.85228E-02 | -3.21853E-01 | 2.57604E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.74 | mm | 0.006 | printed | TABLE-US-00010 or the text next to it |
| ih | image height of the chief ray, magnitude | 82.75 deg | 1.12 | mm | 0.0224 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf` (calculated 0.686025): printed BF is the image distance for the finite
  object (14.36); the calculated value is the infinity back focus.
