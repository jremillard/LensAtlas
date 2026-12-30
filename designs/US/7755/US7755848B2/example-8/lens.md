# Zoom lens, 9 elements, 6.61 to 44.55 mm, f/3.26 to 5.14

- lens: US7755848B2/example-8
- source: US7755848B2
- example: Example 8, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.61 to 44.55
- f_number: 3.26 to 5.14
- half_field_deg: 33.435 to 4.87
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and electronic image pickup
apparatus using the same". It has 9 elements and 7 aspheric surfaces. The focal length is 6.61 to
44.55 mm at f/3.26 to 5.14, with a half field of 33.435 to 4.87 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 10 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d12 | d15 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.61 | 3.26 | 33.435 | 0.7 | 13.25 | 0.1 | 2.89 | 5.43 |
| 2 | 17.26 | 4.84 | 12.59 | 6.81 | 7.94 | 0.49 | 11.43 | 3.5 |
| 3 | 44.55 | 5.14 | 4.87 | 13.68 | 1.68 | 0.96 | 12.41 | 3.22 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.02 | 0.8 | 1.92286 / 18.9 | element 1 |
| 2 | 16.572 | 3.08 | 1.6935 / 53.21 | element 2 |
| 3 | -68.334 | d3 | air | asphere |
| 4 | -21.83 | 0.9 | 1.83481 / 42.71 | element 3, asphere |
| 5 | 8.126 | 1 | air | asphere |
| 6 | 12.507 | 2.01 | 1.92286 / 18.9 | element 4 |
| 7 | -160.265 | 0.44 | air |  |
| 8 | -27.89 | 0.65 | 1.883 / 40.76 | element 5 |
| 9 | 21.047 | d9 | air |  |
| 10 | infinity | 0.14 | air | stop |
| 11 | 5.061 | 2.2 | 1.497 / 81.54 | element 6, asphere |
| 12 | -13.544 | d12 | air | asphere |
| 13 | 7.03 | 1.95 | 1.51633 / 64.14 | element 7 |
| 14 | 49.126 | 0.69 | 1.6668 / 33.05 | element 8 |
| 15 | 3.499 | d15 | air |  |
| 16 | 23.559 | 2.01 | 1.6935 / 53.21 | element 9, asphere |
| 17 | -26.698 | d17 | air | asphere |
| 18 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 19 | infinity | 0.5 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.1738E-05 | -2.24608E-08 | 2.75549E-10 | -2.05321E-12 |
| 4 | 0 | -9.11156E-05 | 8.78426E-06 | -1.22764E-07 | 5.28096E-10 |
| 5 | 0 | -3.85803E-04 | 4.49285E-06 | 2.22686E-07 | -3.14604E-09 |
| 11 | 0 | -7.8065E-04 | -1.15675E-05 | -4.74312E-07 | 2.42119E-07 |
| 12 | 0 | 6.50113E-04 | 9.15799E-07 | 7.50956E-08 | 3.30091E-07 |
| 16 | 0 | 2.91274E-04 | -5.9547E-06 | -2.42391E-06 | 8.28202E-08 |
| 17 | 0 | 2.44954E-04 | -2.01991E-05 | -1.8155E-06 | 6.89403E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.61 | mm | 0.0264 | printed | lens table of Example 8 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.808 | mm | 0.0272 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 17.26 | mm | 0.069 | printed | lens table of Example 8 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.964 | mm | 0.0199 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 44.55 | mm | 0.178 | printed | lens table of Example 8 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.637 | mm | 0.0223 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 6.89012),
  `bf_3` (calculated 4.67493). The patent means something else, or the number was misread.
