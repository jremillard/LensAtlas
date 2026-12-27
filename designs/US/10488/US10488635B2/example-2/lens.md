# Camera lens, 3 elements, 0.67 mm, f/3.06

- lens: US10488635B2/example-2
- source: US10488635B2
- example: Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.67
- f_number: 3.06
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus". It has 3 elements and
4 aspheric surfaces. The focal length is 0.67 mm at f/3.06.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.457 | 0.3 | 1.883 / 40.76 | element 1 |
| 2 | 1.812 | 1.34 | air |  |
| 3 | 2.076 | 2.02 | 1.61441 / 25.11 | element 2, asphere |
| 4 | -45.362 | 0.69 | air | asphere |
| 5 | infinity | 0.1 | air | stop |
| 6 | 0.81 | 1.1 | 1.5255 / 55.2 | element 3, asphere |
| 7 | -0.676 | 0.05 | air | asphere |
| 8 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 9 | infinity | 0.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 9.81846E-03 | -2.04754E-02 | -2.01513E-03 |
| 4 | 0 | -9.55477E-02 | 2.17816E-02 | 0 |
| 6 | 0 | -4.10206E-01 | 5.88124E-01 | 0 |
| 7 | 0 | 2.22004E+00 | -8.19123E+00 | 1.70592E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.67 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
