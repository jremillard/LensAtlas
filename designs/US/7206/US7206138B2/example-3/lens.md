# Zoom lens, 7 elements, 5.9 to 17.4 mm, f/2.88 to 5.33

- lens: US7206138B2/example-3
- source: US7206138B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.9 to 17.4
- f_number: 2.88 to 5.33
- half_field_deg: 32.45 to 11.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens, and electronic imaging system
incorporating the same". It has 7 elements and 3 aspheric surfaces. The focal length is 5.9 to 17.4
mm at f/2.88 to 5.33, with a half field of 32.45 to 11.45 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d12 |
|---|---|---|---|---|---|
| 1 | 5.9 | 2.88 | 32.45 | 14.78 | 4.96 |
| 2 | 10 | 3.75 | 19.6 | 7.04 | 9.41 |
| 3 | 17.4 | 5.33 | 11.45 | 2.3 | 17.39 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.3577 | 0.8 | 1.81078 / 40.92 | element 1 |
| 2 | 7.5927 | 1.37 | air |  |
| 3 | 11.4778 | 1 | 1.5112 / 55.88 | element 2 |
| 4 | 5.45 | 1.99 | air | asphere |
| 5 | 8.729 | 2.06 | 1.79173 / 26.29 | element 3 |
| 6 | 16.7082 | d6 | air |  |
| 7 | infinity | 0.8 | air | stop |
| 8 | 9.3478 | 2.44 | 1.5112 / 55.88 | element 4, asphere |
| 9 | -10.8226 | 0.2 | air |  |
| 10 | 4.4874 | 2.05 | 1.48915 / 70.23 | element 5 |
| 11 | 9.7367 | 0.8 | 1.85504 / 23.78 | element 6 |
| 12 | 3.5568 | d12 | air |  |
| 13 | 107.9537 | 2.07 | 1.5112 / 55.88 | element 7, asphere |
| 14 | -12.1492 | 2.36 | air |  |
| 15 | infinity | 0.96 | 1.54979 / 62.84 |  |
| 16 | infinity | 0.6 | air |  |
| 17 | infinity | 0.5 | 1.51825 / 64.14 |  |
| 18 | infinity | 0.59 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | -0.072 | -5.26E-04 | -1.33E-06 | -7.94E-07 |
| 8 | -2.3238 | -1.81E-04 | -3.3E-06 | -2.09E-08 |
| 13 | -5.0585 | -3.94E-04 | 1.48E-05 | -4.5E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.9 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 10 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 17.4 | mm | 0.0696 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
