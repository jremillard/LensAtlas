# Zoom lens, 8 elements, 4.8 to 23.06 mm, f/3.4 to 6

- lens: US8432623B2/example-5
- source: US8432623B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.8 to 23.06
- f_number: 3.4 to 6
- half_field_deg: 43.79 to 9.11
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and imaging apparatus using the
same". It has 8 elements and 9 aspheric surfaces. The focal length is 4.8 to 23.06 mm at f/3.4 to 6,
with a half field of 43.79 to 9.11 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 4.8 | 3.4 | 43.79 | 14.05 | 1.61 | 2.28 |
| 2 | 10.5 | 5.52 | 19.995 | 4.69 | 7.04 | 2.23 |
| 3 | 23.06 | 6 | 9.11 | 0.15 | 18.69 | 3.2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -35.375 | 0.85 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 6.288 | 1.5 | air | asphere |
| 3 | 10.892 | 1.8 | 2.5 / 19.6 | element 2 |
| 4 | 17.744 | d4 | air |  |
| 5 | infinity | 0 | air |  |
| 6 | 5.033 | 1.5 | 1.85135 / 40.1 | element 3, asphere |
| 7 | 21.321 | 0.8 | 1.902 / 25.1 | element 4 |
| 8 | 6.814 | 0.3 | air | asphere |
| 9 | 6.683 | 1.58 | 2.00069 / 25.46 | element 5 |
| 10 | 3.9 | 1.8 | 1.497 / 81.54 | element 6 |
| 11 | -21.043 | 0.5 | air | asphere |
| 12 | infinity | d12 | air |  |
| 13 | -100 | 3.02 | 1.8044 / 39.59 | element 7, asphere |
| 14 | -14.045 | d14 | air | asphere |
| 15 | -9.8 | 0.85 | 1.497 / 81.61 | element 8, asphere |
| 16 | -57.344 | 0.1 | air | asphere |
| 17 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.31021E-04 | -2.23951E-06 | 5.23239E-10 | 0 |
| 2 | -1.201 | 3.40112E-04 | 8.65082E-06 | -2.26912E-07 | 0 |
| 6 | 0 | -2.80015E-05 | 4.17046E-05 | 1.26993E-06 | 0 |
| 8 | 0 | 9.94918E-04 | 1.42001E-04 | 7.99058E-06 | 0 |
| 11 | 0 | 0.0010862 | -2.60891E-04 | 2.94848E-05 | 0 |
| 13 | 0 | 9.47444E-05 | 1.94588E-06 | 1.67866E-07 | -9.17638E-09 |
| 14 | 0 | 1.5E-04 | -3E-06 | 0 | 0 |
| 15 | 0 | -8.32364E-04 | -8.82701E-05 | 2.18968E-06 | 0 |
| 16 | 0 | -5.77585E-05 | -1.78396E-04 | 1.08789E-05 | -2.68616E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.8 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 1.63 | mm | 0.00652 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 10.5 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 1.63 | mm | 0.00652 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 23.06 | mm | 0.0922 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 1.63 | mm | 0.0115 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 1.61585),
  `bf_2` (calculated 1.61633), `bf_3` (calculated 1.59913). The patent means something else, or the
  number was misread.
- Real rays at F/6 meet at the two shorter focal lengths but spread over about 0.1 mm at the longest
  one, so one printed number of the first lenses may be wrong.
