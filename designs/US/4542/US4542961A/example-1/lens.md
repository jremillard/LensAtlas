# Camera lens, 3 elements, 100 mm, f/3.5

- lens: US4542961A/example-1
- source: US4542961A
- example: Example 1, in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.5
- half_field_deg: 32.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Triplet type objective". It has 3 elements
and one aspheric surface. The focal length is 100 mm at f/3.5, with a half field of 32.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 3.53 behind surface 6, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.22 | 9.42 | 1.7725 / 49.6 | element 1 |
| 2 | 94.14 | 2.61 | air |  |
| 3 | -184.72 | 2.88 | 1.69895 / 30.1 | element 2, asphere |
| 4 | 30.17 | 5.55 | air |  |
| 5 | 153.17 | 5.31 | 1.883 / 40.8 | element 3 |
| 6 | -85.57 | 80.121685 | air | to the image |

Materials are index / Abbe number.

| surface | K | A6 | A8 | A10 |
|---|---|---|---|---|
| 3 | 0 | 1.05E-10 | 4.57E-13 | 2E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space D6 behind the last lens goes to the diaphragm.
