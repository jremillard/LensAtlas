# Wide-angle lens, 7 elements, 1.25 mm, f/2.4

- lens: US7633688B2/example-5
- source: US7633688B2
- example: Example 5, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.25
- f_number: 2.4
- half_field_deg: 105
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Olympus Imaging Corp. from the patent "Image forming optical system". It has 7
elements and 2 aspheric surfaces. The focal length is 1.25 mm at f/2.4, with a half field of 105
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 105 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.3214 | 1 | 1.7859 / 44.2 | element 1 |
| 2 | 4.2461 | 2.405 | air |  |
| 3 | 6.4906 | 1 | 1.62041 / 60.29 | element 2 |
| 4 | 2.7866 | 2.2 | air |  |
| 5 | -14.0681 | 1 | 1.62041 / 60.29 | element 3 |
| 6 | 3.6367 | 1 | air |  |
| 7 | 10.2603 | 2.3 | 1.80518 / 25.42 | element 4 |
| 8 | -4.8061 | 1.78 | air |  |
| 9 | infinity | 0.615 | air | stop |
| 10 | -31.8452 | 1 | 1.78472 / 25.68 | element 5 |
| 11 | 2.4643 | 3.5 | 1.60311 / 60.64 | element 6 |
| 12 | -4.0091 | 0.2 | air |  |
| 13 | 8.6154 | 2 | 1.52542 / 55.78 | element 7, asphere |
| 14 | -8.8168 | 1.379 | air | asphere |
| 15 | infinity | 2.081 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.52 | air |  |
| 17 | infinity | 0.52 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | -5.40588E-03 | 1.51109E-03 | -2.91534E-04 | 3.42809E-05 |
| 14 | 0 | -3.0806E-03 | 9.16385E-05 | 3.96691E-05 | 5.94217E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.25 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Image height 2.01 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height, conic constants, aspheric terms, stop.
