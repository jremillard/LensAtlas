# Zoom lens, 9 elements, 6.63 to 44.55 mm, f/3.3 to 5.25

- lens: US7719774B2/example-4
- source: US7719774B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.63 to 44.55
- f_number: 3.3 to 5.25
- half_field_deg: 33.85 to 4.895
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and electronic image pickup
apparatus using the same". It has 9 elements and 7 aspheric surfaces. The focal length is 6.63 to
44.55 mm at f/3.3 to 5.25. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 6.63 | 3.3 | 33.85 | 0.64 | 12.81 | 2.87 | 5.25 |
| 2 | 11.51 | 4.73 | 19.905 | 0.68 | 8.49 | 10.65 | 4.94 |
| 3 | 44.55 | 5.25 | 4.895 | 12.83 | 1.66 | 13.7 | 3.19 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.006 | 0.8 | 1.92286 / 18.9 | element 1 |
| 2 | 15.977 | 3 | 1.6935 / 53.21 | element 2 |
| 3 | -62.704 | d3 | air | asphere |
| 4 | -22.989 | 0.9 | 1.83481 / 42.71 | element 3, asphere |
| 5 | 8.008 | 1.39 | air | asphere |
| 6 | 10.182 | 1.98 | 1.92286 / 18.9 | element 4 |
| 7 | 62.378 | 0.73 | air |  |
| 8 | -23.718 | 0.6 | 1.883 / 40.76 | element 5 |
| 9 | 25.162 | d9 | air |  |
| 10 | infinity | 0.14 | air | stop |
| 11 | 5.027 | 2.2 | 1.497 / 81.54 | element 6, asphere |
| 12 | -12.074 | 0.1 | air | asphere |
| 13 | 7.9 | 1.95 | 1.51633 / 64.14 | element 7 |
| 14 | 33.216 | 0.69 | 1.6668 / 33.05 | element 8 |
| 15 | 3.627 | d15 | air |  |
| 16 | 24 | 1.97 | 1.6935 / 53.21 | element 9, asphere |
| 17 | -26.936 | d17 | air | asphere |
| 18 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 19 | infinity | 0.5 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.59974E-05 | -4.42324E-08 | 1.8441E-10 | -3.58654E-13 |
| 4 | 0 | 5.75994E-05 | -9.85323E-07 | 9.63724E-08 | -1.08278E-09 |
| 5 | 0 | -2.49956E-04 | 7.63525E-06 | -6.41552E-07 | 2.1127E-08 |
| 11 | 0 | -1.07374E-03 | 5.5266E-06 | -2.37896E-06 | 1.85262E-07 |
| 12 | 0 | 4.77468E-04 | 1.87922E-05 | -1.97636E-06 | 2.42875E-07 |
| 16 | 0 | 2.46144E-05 | 2.2961E-05 | -3.04556E-06 | 5.72624E-08 |
| 17 | 0 | 8.68126E-21 | 7.52396E-06 | -2.43406E-06 | 4.93919E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.63 | mm | 0.0265 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.659 | mm | 0.0266 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 11.51 | mm | 0.046 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 6.407 | mm | 0.0256 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 44.55 | mm | 0.178 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.628 | mm | 0.038 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 6.71018),
  `bf_3` (calculated 4.65709). The patent means something else, or the number was misread.
