# Wide-angle lens, 4 elements, 16.085 mm, f/2.85

- lens: US5808808A/example-6
- source: US5808808A
- example: Example 6, in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.085
- f_number: 2.85
- half_field_deg: 53.37
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Olympus Optical Co., Ltd. from the patent "Wide-angle lens system". It has 4
elements and 4 aspheric surfaces. The focal length is 16.085 mm at f/2.85, with a half field of
53.37 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 53.37 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.448 | 3.559 | 1.51728 / 69.56 | element 1, asphere |
| 2 | 12.4791 | 28.039 | air | asphere |
| 3 | infinity | 0.9 | air | stop |
| 4 | 12.0167 | 4.807 | 1.84666 / 23.88 | element 2 |
| 5 | 6.6074 | 6.895 | 1.6779 / 55.33 | element 3 |
| 6 | -71.6695 | 11.8 | air | asphere |
| 7 | -9.5672 | 2 | 1.497 / 81.61 | element 4 |
| 8 | -13.9833 | 7.029752 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 3.4996E-05 | -7.074E-08 | 3.479E-11 | 2.8106E-14 |
| 2 | 0 | 4.6106E-05 | 9.3818E-08 | 1.1243E-09 | -4.6402E-12 |
| 6 | 0 | 1.1463E-04 | -3.2515E-07 | 1.6769E-08 | -3.156E-10 |
| 8 | 0 | 4.656E-05 | 5.6073E-07 | -6.1941E-09 | 3.1651E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.085 | mm | 0.0643 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The picture is sharp near the axis but less so towards the edge (blur 0.35 mm at 12 mm image
  height). Perhaps an aspheric term is misprinted, but no change of one digit repairs it.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
