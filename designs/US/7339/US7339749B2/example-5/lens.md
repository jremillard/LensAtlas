# Zoom lens, 6 elements, 6.46 to 18.59 mm, f/3 to 5.33

- lens: US7339749B2/example-5
- source: US7339749B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.46 to 18.59
- f_number: 3 to 5.33
- half_field_deg: 30.396 to 10.907
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation and Olympus Imaging Corp. from the patent "Zoom lens and imaging
system incorporating it". It has 6 elements and 5 aspheric surfaces. The focal length is 6.46 to
18.59 mm at f/3 to 5.33, with a half field of 30.4 to 10.91 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 6.46 | 3 | 30.396 | 14.25 | 5.76 | 1.18 |
| 2 | 11 | 3.91 | 18.131 | 6.4 | 10.11 | 1 |
| 3 | 18.59 | 5.33 | 10.907 | 1.4 | 16.81 | 1.56 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.804 | 0.9 | 1.804 / 46.57 | element 1 |
| 2 | 6.218 | 1.95 | air |  |
| 3 | 15.243 | 2 | 1.84666 / 23.78 | element 2, asphere |
| 4 | 43.725 | d4 | air | asphere |
| 5 | infinity | 0.1 | air | stop |
| 6 | 45 | 2 | 1.58313 / 59.38 | element 3, asphere |
| 7 | -7.732 | 0.2 | air | asphere |
| 8 | 4.026 | 1.8 | 1.60311 / 60.64 | element 4 |
| 9 | 6.815 | 0.8 | 1.84666 / 23.78 | element 5 |
| 10 | 3.066 | d10 | air |  |
| 11 | 60.253 | 2.51 | 1.52542 / 55.78 | element 6 |
| 12 | -10.285 | d12 | air | asphere |
| 13 | infinity | 0.96 | 1.54771 / 62.84 |  |
| 14 | infinity | 0.8 | air |  |
| 15 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.838 | -6.54143E-05 | -3.82957E-05 | 2.14452E-06 | -4.23358E-08 |
| 4 | 0 | -3.73404E-04 | -4.02332E-05 | 2.38711E-06 | -5.3481E-08 |
| 6 | -4.773 | -1.6335E-03 | -6.65602E-05 | -2.50994E-06 | 0 |
| 7 | 2.932 | -5.94103E-05 | -2.65976E-05 | 2.3354E-06 | 0 |
| 12 | -0.704 | 1.73265E-04 | 1.85462E-06 | -1.45809E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.46 | mm | 0.0258 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 11 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 18.59 | mm | 0.0744 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
