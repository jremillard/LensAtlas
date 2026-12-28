# Wide-angle lens, 4 elements, 1 mm, f/4.5

- lens: US10642005B2/example-5
- source: US10642005B2
- example: Example 5, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 4.5
- half_field_deg: 87.2
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus and optical
apparatus using the same". It has 4 elements and 6 aspheric surfaces. The focal length is 1 mm at
f/4.5, with a half field of 87.2 degrees.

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
- Half field: 87.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.266 | 0.35 | 1.5311 / 56 | element 1 |
| 2 | 1.302 | 0.89 | air |  |
| 3 | -5.85 | 0.35 | 1.5311 / 56 | element 2, asphere |
| 4 | 0.835 | 0.24 | air | asphere |
| 5 | 0.733 | 0.81 | 1.585 / 30 | element 3, asphere |
| 6 | -1.5 | 0.03 | air | asphere |
| 7 | infinity | 0.06 | air | stop |
| 8 | infinity | 0.61 | air |  |
| 9 | 2.209 | 0.95 | 1.5311 / 56 | element 4, asphere |
| 10 | -15.578 | 0.68 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -5.91753E-02 | -3.2938E-02 | 1.08336E-03 |
| 4 | 0 | -2.56359E-01 | -1.89685E-01 | -9.64225E-02 |
| 5 | -1.751 | 2.94042E-02 | -1.17809E-02 | 3.0068E-02 |
| 6 | 0 | 1.33106E-01 | -5.35349E-02 | 5.2175E-03 |
| 9 | 0 | -2.09685E-01 | 3.58779E-02 | -2.39322E-03 |
| 10 | 0 | -3.14701E-02 | -1.06856E-01 | -2.11857E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.68 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 87.2 deg | 1.14 | mm | 0.0228 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, conic
  constants.
- **Doubtful value** `bf` (calculated 0.611894): printed BF is the image distance for the finite
  object (14.36); the calculated value is the infinity back focus.
- **Doubtful value** `ih` (no ray gets through): compared at 43.6 deg; IH 1.14 belongs to 87.2 deg.
