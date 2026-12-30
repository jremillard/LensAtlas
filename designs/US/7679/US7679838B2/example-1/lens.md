# Zoom lens, 5 elements, 6.12 to 17.81 mm, f/2.94 to 5.43

- lens: US7679838B2/example-1
- source: US7679838B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 3
- object: infinity
- focal_length_mm: 6.12 to 17.81
- f_number: 2.94 to 5.43
- half_field_deg: 30.12 to 11.27
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus including the
same". It has 5 elements and 6 aspheric surfaces. The focal length is 6.12 to 17.81 mm at f/2.94 to
5.43, with a half field of 30.12 to 11.27 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d7 | d9 |
|---|---|---|---|---|---|---|
| 1 | 6.12 | 2.94 | 30.12 | 10.51 | 1.13 | 7.77 |
| 2 | 11.65 | 4.06 | 16.94 | 4 | 1.73 | 12.23 |
| 3 | 17.81 | 5.43 | 11.27 | 1.36 | 2.08 | 17.41 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -18.386 | 0.6 | 1.48749 / 70.2 | element 1, asphere |
| 2 | 4.824 | 0.34 | 1.63555 / 22.7 | element 2 |
| 3 | 6.269 | d3 | air | asphere |
| 4 | 4.114 | 2.35 | 1.58313 / 59.4 | element 3, asphere |
| 5 | -10.675 | 0.18 | air |  |
| 6 | 9.909 | 0.67 | 1.7552 / 27.5 | element 4 |
| 7 | 2.955 | d7 | air | asphere |
| 8 | 17.454 | 1.41 | 1.71999 / 50.2 | element 5, asphere |
| 9 | -13.255 | d9 | air | asphere |
| 10 | infinity | 1 | 1.51633 / 64.1 |  |
| 11 | infinity | 0.45 | air | to the image |

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -101.5047 | -6.10011E-04 | 6.09797E-05 | -9.27463E-07 | -1.47183E-08 |
| 3 | -0.541522 | 8.66666E-04 | -9.11009E-05 | 1.43989E-05 | -4.96888E-07 |
| 4 | -0.664615 | -1.61924E-03 | -7.11117E-05 | -1.21187E-05 | 7.87576E-07 |
| 7 | -0.535901 | 3.56433E-03 | 5.78051E-05 | -1.24121E-04 | 1.17623E-06 |
| 8 | 0 | 5.23646E-03 | 2.82215E-04 | -1.78764E-05 | 5.89986E-07 |
| 9 | -11.96716 | 1.9943E-03 | 2.49598E-04 | 2.08708E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.12 | mm | 0.0245 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.45 | mm | 0.006 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 11.65 | mm | 0.0466 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 17.81 | mm | 0.0712 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it between the vertex and the edge of the front surface of the second lens
  unit. So the front surface of that unit, surface 4, is taken.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 0.436021). The
  patent means something else, or the number was misread.
