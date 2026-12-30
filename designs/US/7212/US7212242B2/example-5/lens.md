# Zoom lens, 4 elements, 5.7 to 10.5 mm, f/2.84 to 3.86

- lens: US7212242B2/example-5
- source: US7212242B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.7 to 10.5
- f_number: 2.84 to 3.86
- half_field_deg: 3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Electronic image pickup system". It has 4
elements and 8 aspheric surfaces. The focal length is 5.7 to 10.5 mm at f/2.84 to 3.86, with a half
field of 3 degrees. The table gives 3 positions.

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
- Field: not given in the lens table for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d9 |
|---|---|---|---|---|---|
| 1 | 5.7 | 2.84 | 3 | 5.79 | 3.55 |
| 2 | 7.6 | 3.24 | not given | 3.28 | 4.78 |
| 3 | 10.5 | 3.86 | not given | 1.2 | 6.67 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -12.193 | 1.2 | 1.788 / 47.37 | element 1, asphere |
| 2 | 10.585 | 1.14 | air | asphere |
| 3 | 6.202 | 0.84 | 1.84666 / 23.78 | element 2, asphere |
| 4 | 7.845 | d4 | air | asphere |
| 5 | infinity | 0.8 | air | stop |
| 6 | 3.456 | 3.1 | 1.6935 / 53.21 | element 3, asphere |
| 7 | -5.866 | 0 | air | asphere |
| 8 | 59.892 | 0.8 | 1.80518 / 25.42 | element 4, asphere |
| 9 | 3.4 | d9 | air | asphere |
| 10 | infinity | 1.44 | 1.54771 / 62.84 |  |
| 11 | infinity | 0.8 | air |  |
| 12 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 13 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 7.28875E-03 | -3.16079E-04 | 5.5924E-06 |
| 2 | 0 | 6.08993E-03 | 7.9222E-04 | -3.77695E-05 |
| 3 | 0 | -8.25212E-03 | 1.05654E-03 | -5.98956E-05 |
| 4 | 0 | -8.12513E-03 | 7.44821E-04 | -4.70205E-05 |
| 6 | 0 | -5.56006E-04 | 3.61032E-05 | -1.57815E-05 |
| 7 | 0 | 2.56154E-03 | -5.93015E-04 | 8.21499E-05 |
| 8 | 0 | -1.61498E-02 | 2.62229E-04 | 1.117E-04 |
| 9 | 0 | -1.33711E-02 | 1.83066E-03 | 1.80922E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.7 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 7.6 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 10.5 | mm | 0.051 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
