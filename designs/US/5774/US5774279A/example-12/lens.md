# Camera lens, 5 elements, 3.3 mm, f/2.5

- lens: US5774279A/example-12
- source: US5774279A
- example: Example 12, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.3
- f_number: 2.5
- half_field_deg: 40.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Konica Corporation from the patent "Retrofoucus photographic lens". It has 5
elements and 3 aspheric surfaces. The focal length is 3.3 mm at f/2.5, with a half field of 40.2
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 2.15 behind surface 4, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 687.805 | 1 | 1.492 / 57 | element 1, asphere |
| 2 | 3.037 | 5 | air |  |
| 3 | infinity | 1.7 | 1.492 / 57 |  |
| 4 | infinity | 4.3 | air |  |
| 5 | 5.108 | 2.4 | 1.60311 / 60.7 | element 2 |
| 6 | -5.224 | 0.5 | air |  |
| 7 | -3.751 | 1 | 1.583 / 30 | element 3, asphere |
| 8 | -10.272 | 0.2 | air |  |
| 9 | 6.464 | 2.5 | 1.492 / 57 | element 4 |
| 10 | -4.619 | 0.5 | air | asphere |
| 11 | -3.759 | 1 | 1.84666 / 23.8 | element 5 |
| 12 | -21.191 | 1 | air |  |
| 13 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 14 | infinity | 2.064158 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 6.11713E-04 | -8.43925E-07 | -1.51377E-07 | 9.03392E-09 |
| 7 | 0 | -1.22546E-03 | 9.0396E-05 | 5.27629E-06 | 0 |
| 10 | 0 | -5.03391E-04 | 2.64475E-04 | -1.23768E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.3 | mm | 0.051 | printed | lens table of Example 12 in text.md |
| bf | paraxial focus from the last surface of the table |  | 2.06 | mm | 0.00824 | printed | lens table of Example 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that the low-pass filter is in front of the aperture stop and the stop in
  front of the first positive lens behind it. The place in this space is not printed.
