# Camera lens, 5 elements, 3.3 mm, f/2.5

- lens: US5774279A/example-10
- source: US5774279A
- example: Example 10, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.3
- f_number: 2.5
- half_field_deg: 41.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Konica Corporation from the patent "Retrofoucus photographic lens". It has 5
elements and 4 aspheric surfaces. The focal length is 3.3 mm at f/2.5, with a half field of 41.1
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100 | 1.2 | 1.497 / 55.8 | element 1, asphere |
| 2 | 3.13 | 5 | air |  |
| 3 | infinity | 1.7 | 1.492 / 57 |  |
| 4 | infinity | 4.3 | air |  |
| 5 | 7.023 | 2.4 | 1.60311 / 60.7 | element 2 |
| 6 | -7.023 | 0.6 | air |  |
| 7 | -6.642 | 1 | 1.583 / 30 | element 3, asphere |
| 8 | -29.844 | 0.2 | air |  |
| 9 | 4.747 | 2.6 | 1.497 / 55.8 | element 4, asphere |
| 10 | -4.1 | 0.2 | air | asphere |
| 11 | -5.268 | 0.7 | 1.84666 / 23.8 | element 5 |
| 12 | 96.82 | 1 | air |  |
| 13 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 14 | infinity | 3.095396 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 3.69308E-04 | 1.55092E-05 | -1.07714E-06 | 2.70633E-08 |
| 7 | 0 | 1.08415E-03 | -2.59208E-04 | -8.24945E-06 | 0 |
| 9 | 0 | -3.43277E-03 | 1.49724E-04 | 5.36412E-06 | 0 |
| 10 | 0 | 1.53915E-03 | 4.71653E-05 | 1.64258E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.3 | mm | 0.051 | printed | lens table of Example 10 in text.md |
| bf | paraxial focus from the last surface of the table |  | 2.81 | mm | 0.0112 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 3.0954). The
  patent means something else, or the number was misread.
