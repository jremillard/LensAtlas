# Zoom lens, 9 elements, 5 to 59.99 mm, f/2.88 to 3

- lens: US6069743A/example-6
- source: US6069743A
- example: Example 6, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5 to 59.99
- f_number: 2.88 to 3
- half_field_deg: 32.78 to 2.84
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 9 elements and 3
aspheric surfaces. The focal length is 5 to 59.99 mm at f/2.88 to 3, with a half field of 32.78 to
2.84 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d13 | d14 | d16 | d19 | d23 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5 | 2.88 | 32.785 | 1 | 23.697 | 2.111 | 8.655 | 5.865 | 1.739007 |
| 2 | 17.3 | 3.14 | 10.74 | 14.797 | 9.9 | 1 | 6.586 | 9.045 | 1.746306 |
| 3 | 59.99 | 3 | 2.84 | 23.697 | 1 | 1 | 10.966 | 4.665 | 1.734613 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 87.371 | 1.4 | 1.84666 / 23.78 | element 1 |
| 2 | 35.26612 | 0 | 1001 / -3.45 | diffractive layer |
| 3 | 35.26663 | 1 | air | asphere |
| 4 | 36.752 | 6 | 1.734 / 51.47 | element 2 |
| 5 | -257.305 | 0.15 | air |  |
| 6 | 27.663 | 3.6 | 1.713 / 53.87 | element 3 |
| 7 | 78.857 | d7 | air |  |
| 8 | 58.825 | 0.9 | 1.83481 / 42.72 | element 4 |
| 9 | 8.6 | 3.6 | air |  |
| 10 | -17.36 | 0.9 | 1.62041 / 60.29 | element 5 |
| 11 | 8.374 | 0.5 | air |  |
| 12 | 9.515 | 2.5 | 1.84666 / 23.78 | element 6 |
| 13 | 40.938 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 12.73 | 2.5 | 1.48749 / 70.23 | element 7, asphere |
| 16 | 1199.045 | d16 | air |  |
| 17 | 13.05 | 0.9 | 1.84666 / 23.78 | element 8 |
| 18 | 6.755 | 7 | 1.6968 / 55.53 | element 9 |
| 19 | -54.284 | d19 | air | asphere |
| 20 | infinity | 2 | 1.54771 / 62.84 |  |
| 21 | infinity | 1 | air |  |
| 22 | infinity | 1 | 1.51633 / 64.14 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.32083E-10 | 6.04192E-14 | -3.02923E-17 | 0 |
| 15 | 0 | -1.0271E-04 | 7.6575E-06 | -8.0742E-07 | 3.0263E-08 |
| 19 | 0 | 1.2022E-04 | 2.4095E-06 | -2.4794E-07 | 7.0069E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5 | mm | 0.051 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 17.3 | mm | 0.0692 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 59.99 | mm | 0.24 | printed | lens table of Example 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.74 | mm | 0.00696 | printed | lens table of Example 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.75 | mm | 0.007 | printed | lens table of Example 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.74 | mm | 0.00696 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent describes the diffractive surface as a thin layer with the index 1001 and the Abbe
  number -3.45, whose two faces have nearly the same radius. The layer is in the table as printed.
