# Zoom lens, 5 elements, 35 to 70 mm, f/4.6 to 7.73

- lens: US5353160A/example-2
- source: US5353160A
- example: Example 2, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35 to 70
- f_number: 4.6 to 7.73
- half_field_deg: 31.7 to 17.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Three-unit compact zoom lens system". It
has 5 elements and 2 aspheric surfaces. The focal length is 35 to 70 mm at f/4.6 to 7.73, with a
half field of 31.7 to 17.2 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 35 | 4.6 | 31.7 | 2.99 | 11.8 | 9.41889 |
| 2 | 49.5 | 5.93 | 23.6 | 7.305 | 7.485 | 19.885314 |
| 3 | 70 | 7.73 | 17.2 | 10.75 | 4.04 | 34.318206 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.821 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 10.376 | 1 | air |  |
| 3 | 10.565 | 3 | 1.48749 / 70.2 | element 2 |
| 4 | 28.054 | d4 | air |  |
| 5 | infinity | 1.9 | air | stop |
| 6 | -9.151 | 1 | 1.7859 / 44.18 | element 3 |
| 7 | -10.812 | 2.9 | air |  |
| 8 | 127.123 | 3.31 | 1.51633 / 64.15 | element 4 |
| 9 | -13.437 | d9 | air | asphere |
| 10 | -12.164 | 1.7 | 1.56873 / 63.16 | element 5, asphere |
| 11 | -1000 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | 1.0274E-04 | 1.3034E-06 | 5.6074E-08 | 1.0698E-10 |
| 10 | 0 | 1.0698E-04 | 1.7052E-07 | 4.0854E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35 | mm | 0.14 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.42 | mm | 0.0377 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 49.5 | mm | 0.198 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 19.89 | mm | 0.0796 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 70 | mm | 0.28 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 34.32 | mm | 0.137 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Asphere: A10 of surface 9 and A4 of surface 10 are printed with the same digits, 0.10698. This
  looks like a copying mistake of the patent. The values are kept as printed.
