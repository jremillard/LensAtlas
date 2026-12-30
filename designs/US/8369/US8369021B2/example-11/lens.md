# Zoom lens, 8 elements, 10.25 to 29.3 mm, f/3.21 to 5.58

- lens: US8369021B2/example-11
- source: US8369021B2
- example: Example 11, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.25 to 29.3
- f_number: 3.21 to 5.58
- half_field_deg: 41.4 to 16.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system, optical apparatus equipped
therewith, and method for zooming zoom lens system". It has 8 elements and 2 aspheric surfaces. The
focal length is 10.25 to 29.3 mm at f/3.21 to 5.58, with a half field of 41.4 to 16.2 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d15 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 10.25 | 3.21 | 41.4 | 20.44984 | 1.64146 | 9.83676 | 5.000099 |
| 2 | 17.3 | 4.06 | 26.5 | 8.24323 | 3.10308 | 15.68322 | 5.000158 |
| 3 | 29.3 | 5.58 | 16.2 | 0.97475 | 5.59093 | 25.63465 | 5.000306 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.1037 | 2 | 1.864 / 40.6 | element 1 |
| 2 | 8.2285 | 5.5949 | air | asphere |
| 3 | 94.5412 | 1 | 1.67 / 57.3 | element 2 |
| 4 | 24.7165 | 0.6593 | air |  |
| 5 | 16.6381 | 2.5 | 1.84666 / 23.8 | element 3 |
| 6 | 43.9787 | d6 | air |  |
| 7 | 12.6258 | 1.7554 | 1.755 / 52.3 | element 4 |
| 8 | 98.1126 | 0.99 | air |  |
| 9 | infinity | 0.99 | air | stop |
| 10 | 13.0084 | 2 | 1.497 / 81.1 | element 5 |
| 11 | -30.8291 | 1 | 1.85026 / 32.3 | element 6 |
| 12 | 19.4682 | 3.3586 | air |  |
| 13 | 31.81 | 1.1794 | 1.497 / 81.1 | element 7 |
| 14 | -33.4999 | 1.6157 | 1.902 / 25.1 | element 8 |
| 15 | -55.0127 | d15 | air | asphere |
| 16 | infinity | d16 | air |  |
| 17 | infinity | 3.07 | 1.5168 / 64.2 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.4429 | 1.095E-05 | -1.6781E-08 | 1.1859E-09 | -2.1002E-11 |
| 15 | -156.719 | 3.9178E-05 | 5.3739E-06 | -2.2606E-07 | 9.6556E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.25 | mm | 0.041 | printed | lens table of Example 11 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5 | mm | 0.051 | printed | lens table of Example 11 in text.md |
| f_2 | focal length | position 2 | 17.3 | mm | 0.0692 | printed | lens table of Example 11 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5 | mm | 0.051 | printed | lens table of Example 11 in text.md |
| f_3 | focal length | position 3 | 29.3 | mm | 0.117 | printed | lens table of Example 11 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5 | mm | 0.051 | printed | lens table of Example 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 5.0001),
  `bf_2` (calculated 5.00016), `bf_3` (calculated 5.00031). The patent means something else, or the
  number was misread.
