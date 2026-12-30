# Miniature camera lens, 3 elements, 2.8 mm, f/2.88

- lens: US7602560B2/example-5
- source: US7602560B2
- example: Example 5, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.8
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup apparatus and mobile terminal". It has 3 elements and 6 aspheric surfaces. The focal length
is 2.8 mm at f/2.88.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: -0.14 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 1.75.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.895 | 0.58 | 1.58913 / 61.2 | element 1, asphere |
| 2 | 1.408 | 0.44 | air | asphere |
| 3 | 8.464 | 0.51 | 1.80518 / 25.4 | element 2, asphere |
| 4 | 2.637 | 0.21 | air | asphere |
| 5 | 1.559 | 0.82 | 1.58913 / 61.2 | element 3, asphere |
| 6 | 2.377 | 0.22 | air | asphere |
| 7 | infinity | 0.4 | 1.51633 / 64.1 |  |
| 8 | infinity | 0.163981 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -2.0163 | 3.4481E-01 | 9.8533E-01 | -7.3515E+00 | 2.887E+01 | -4.0085E+01 |
| 2 | 2.4528 | 1.5684E-01 | 3.625E-01 | 1.9929E-01 | 5.4014E+00 | -2.1887E-01 |
| 3 | -30 | -2.2804E-01 | 3.5269E-01 | -9.6642E-01 | 9.9263E-01 | -2.3848E-01 |
| 4 | -7.0103 | -4.5404E-01 | 8.4922E-01 | -1.0562E+00 | 7.2172E-01 | -2.0321E-01 |
| 5 | -9.7283 | -2.8489E-01 | 1.4383E-01 | -8.8897E-03 | -1.2119E-02 | 2.3934E-03 |
| 6 | -1.6155 | -1.8936E-01 | 4.3371E-02 | -1.3456E-02 | 4.5319E-03 | -8.1127E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.8 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.19 | mm | 0.006 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 0.163981). The
  patent means something else, or the number was misread.
- Stop: the patent lists the diaphragm first, 0.14 mm behind the vertex of surface 1. The number is
  negative because of that.
- Field: half of the image diagonal 2Y = 3.5 mm that the table prints.
