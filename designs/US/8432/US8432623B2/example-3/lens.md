# Zoom lens, 9 elements, 4.8 to 23.06 mm, f/3.4 to 6

- lens: US8432623B2/example-3
- source: US8432623B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.8 to 23.06
- f_number: 3.4 to 6
- half_field_deg: 87.6 to 8.99
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and imaging apparatus using the
same". It has 9 elements and 8 aspheric surfaces. The focal length is 4.8 to 23.06 mm at f/3.4 to 6,
with a half field of 87.6 to 8.99 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d12 | d15 |
|---|---|---|---|---|---|---|
| 1 | 4.8 | 3.4 | 87.6 | 15.81 | 2.15 | 2.54 |
| 2 | 10.5 | 5.33 | 19.82 | 5.04 | 7.27 | 2.8 |
| 3 | 23.06 | 6 | 8.99 | 0.15 | 19.23 | 3.2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -25.659 | 0.85 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 6.608 | 1.3 | air | asphere |
| 3 | 10.971 | 1.8 | 2.0018 / 19.3 | element 2 |
| 4 | 33.981 | d4 | air |  |
| 5 | infinity | 0 | air |  |
| 6 | 5.024 | 1.5 | 1.85135 / 40.1 | element 3, asphere |
| 7 | 17.751 | 0.8 | 1.902 / 25.1 | element 4 |
| 8 | 5.552 | 0.3 | air | asphere |
| 9 | 5.958 | 1.37 | 2.00069 / 25.46 | element 5 |
| 10 | 4.1 | 1.78 | 1.497 / 81.54 | element 6 |
| 11 | -20.83 | 0.5 | air | asphere |
| 12 | infinity | d12 | air |  |
| 13 | -100 | 0.6 | 1.883 / 40.76 | element 7 |
| 14 | 10.71 | 2.3 | 1.73077 / 40.5 | element 8 |
| 15 | -10.334 | d15 | air | asphere |
| 16 | -9.8 | 0.85 | 1.497 / 81.61 | element 9, asphere |
| 17 | -136.225 | 0.1 | air | asphere |
| 18 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.5 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 3.02648E-04 | -3.02179E-06 | 2.06812E-09 | 0 |
| 2 | -1.555 | 5.08575E-04 | 5.8569E-06 | -2.18104E-07 | 0 |
| 6 | 0 | -5.83771E-05 | 3.77259E-05 | -2.066E-08 | -2.90326E-07 |
| 8 | 0 | 7.80955E-04 | 1.45798E-04 | 2.57057E-06 | 0 |
| 11 | 0 | 1.18953E-03 | -1.82907E-04 | 2.51404E-05 | 0 |
| 15 | 0 | 1.5E-04 | -3E-06 | 1.30368E-06 | 0 |
| 16 | 0 | -1.12047E-03 | -3.12468E-05 | 1.30368E-06 | 0 |
| 17 | 0 | 1.85833E-04 | -1.66266E-04 | 1.12858E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.8 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 1.63 | mm | 0.00652 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 10.5 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 1.63 | mm | 0.00652 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 23.06 | mm | 0.0922 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 1.63 | mm | 0.0115 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_2` (calculated 1.64525),
  `bf_3` (calculated 1.64809). The patent means something else, or the number was misread.
