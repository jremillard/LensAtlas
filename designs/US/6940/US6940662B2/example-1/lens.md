# Camera lens, 5 elements, 5.15 mm, f/2.8

- lens: US6940662B2/example-1
- source: US6940662B2
- example: Example 1, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.15
- f_number: 2.8
- half_field_deg: 28.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Lens system and camera having the same". It
has 5 elements and one aspheric surface. The focal length is 5.15 mm at f/2.8, with a half field of
28.5 degrees.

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
- Half field: 28.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.112 | 0.7 | 1.60311 / 60.6 | element 1 |
| 2 | 3.435 | 3.6 | air |  |
| 3 | 6.261 | 1.6 | 1.804 / 46.6 | element 2 |
| 4 | -10.791 | 1.38 | air |  |
| 5 | infinity | 1.82 | air | stop |
| 6 | -2.97 | 0.7 | 1.84666 / 23.9 | element 3 |
| 7 | 30.38 | 0.11 | air |  |
| 8 | -866.466 | 2.1 | 1.7725 / 49.6 | element 4 |
| 9 | -4.314 | 0.2 | air |  |
| 10 | 6.536 | 2.5 | 1.58313 / 59.4 | element 5 |
| 11 | -34.312 | 2.37 | air | asphere |
| 12 | infinity | 2.5 | 1.51633 / 64.1 |  |
| 13 | infinity | 1.001067 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | -547.801 | -3.07806E-04 | 2.79551E-04 | -2.65951E-05 | 1.1933E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.15 | mm | 0.0206 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
