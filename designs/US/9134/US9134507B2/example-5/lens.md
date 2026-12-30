# Camera lens, 7 elements, 18.34 mm, f/2.86

- lens: US9134507B2/example-5
- source: US9134507B2
- example: Example 5, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.34
- f_number: 2.86
- half_field_deg: 38.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH COMPANY, LTD. from the patent "Imaging lens, camera, and portable information
terminal device". It has 7 elements and 2 aspheric surfaces. The focal length is 18.34 mm at f/2.86,
with a half field of 38.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -51.599 | 0.8 | 1.48749 / 70.45 | element 1 |
| 2 | 16.2 | 1.62 | air | asphere |
| 3 | -20.195 | 0.8 | 1.74077 / 27.76 | element 2 |
| 4 | -77.866 | 0.2 | air |  |
| 5 | 17.381 | 2.39 | 1.83481 / 42.72 | element 3 |
| 6 | -14.223 | 0.8 | 1.76182 / 26.61 | element 4 |
| 7 | -26.356 | 1.51 | air |  |
| 8 | infinity | 1 | air | stop |
| 9 | 13.693 | 3.11 | 1.83481 / 42.72 | element 5 |
| 10 | -8.619 | 0.8 | 1.6727 / 32.17 | element 6 |
| 11 | 12.644 | 2.02 | air |  |
| 12 | -12.12 | 1.2 | 1.8061 / 40.73 | element 7 |
| 13 | -13.772 | 12.28 | air | asphere |
| 14 | infinity | 1.4 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.497159 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 3.4263 | 1.82031E-04 | 2.87806E-08 | 1.09332E-07 | -1.1934E-09 |
| 13 | -2.05587 | 1.76087E-04 | 3.91574E-06 | 1.04887E-07 | -4.66251E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.34 | mm | 0.0734 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
