# Zoom lens, 7 elements, 9 to 27 mm, f/2.8 to 4.08

- lens: US6016228A/example-7
- source: US6016228A
- example: Example 7, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9 to 27
- f_number: 2.8 to 4.08
- half_field_deg: 33.12 to 11.24
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co. Ltd. from the patent "Zoom lens system". It has 7 elements and
one aspheric surface. The focal length is 9 to 27 mm at f/2.8 to 4.08, with a half field of 33.12 to
11.24 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d8 | d9 | d13 | d15 | d21 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 9 | 2.8 | 33.124 | 1 | 21.927 | 15.138 | 4.178 | 2 | 1.289921 |
| 2 | 15.59 | 3.418 | 19.148 | 10.862 | 12.065 | 7.434 | 10.022 | 3.861 | 1.289828 |
| 3 | 27 | 4.082 | 11.239 | 19.927 | 3 | 1.5 | 12.418 | 7.399 | 1.289728 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.3926 | 4.5069 | 1.6968 / 55.53 | element 1 |
| 2 | infinity | d2 | air |  |
| 3 | 61.3654 | 1.6283 | 1.60311 / 60.64 | element 2 |
| 4 | 16.844 | 4.4851 | air |  |
| 5 | -118.1919 | 1.382 | 1.51633 / 64.14 | element 3 |
| 6 | 14.0448 | 5.9891 | air |  |
| 7 | 18.2335 | 3.0078 | 1.84666 / 23.78 | element 4 |
| 8 | 25.3491 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 28.4847 | 4.727 | 1.72916 / 54.68 | element 5 |
| 11 | -18.6604 | 0.1186 | air |  |
| 12 | -17.0347 | 0.9 | 1.84666 / 23.78 | element 6 |
| 13 | -75.5981 | d13 | air |  |
| 14 | 114.218 | 3.4652 | 1.56384 / 60.67 | element 7, asphere |
| 15 | -19.3116 | d15 | air |  |
| 16 | infinity | 21 | 1.51633 / 64.14 |  |
| 17 | infinity | 1 | air |  |
| 18 | infinity | 1 | 1.51 / 75 |  |
| 19 | infinity | 1 | air |  |
| 20 | infinity | 0.8 | 1.523 / 55 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | -1 | -5.3935E-05 | 4.1946E-08 | -9.5303E-10 | 1.0291E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9 | mm | 0.051 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 15.59 | mm | 0.0624 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 27 | mm | 0.108 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
