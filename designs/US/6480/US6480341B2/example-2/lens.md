# Zoom lens, 8 elements, 25.2 to 66.5 mm, f/4.1 to 7.98

- lens: US6480341B2/example-2
- source: US6480341B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 25.2 to 66.5
- f_number: 4.1 to 7.98
- half_field_deg: 41.62 to 17.61
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length lens system". It has 8
elements and 4 aspheric surfaces. The focal length is 25.2 to 66.5 mm at f/4.1 to 7.98, with a half
field of 41.62 to 17.61 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d12 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 25.2 | 4.1 | 41.615 | 2.7071 | 2.8164 | 9.1567 | 7.397072 |
| 2 | 38 | 5.46 | 29.26 | 5.9253 | 1.7739 | 5.6792 | 17.841575 |
| 3 | 50 | 6.45 | 22.915 | 9.2335 | 1.1459 | 4.0139 | 26.551913 |
| 4 | 66.5 | 7.98 | 17.605 | 14.6653 | 0.5125 | 2.7371 | 36.687514 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -134.8633 | 0.9 | 1.84666 / 23.83 | element 1 |
| 2 | 217.7687 | 0.1 | air |  |
| 3 | 30.9343 | 2.1 | 1.51823 / 58.96 | element 2 |
| 4 | -286.2467 | d4 | air |  |
| 5 | -21.1047 | 0.8 | 1.7433 / 49.23 | element 3, asphere |
| 6 | 16.5428 | 0.3 | air |  |
| 7 | 12.5094 | 1.5 | 1.76182 / 26.55 | element 4 |
| 8 | 21.4485 | d8 | air |  |
| 9 | infinity | 0.85 | air | stop |
| 10 | 13.692 | 1.5 | 1.92286 / 20.88 | element 5 |
| 11 | 9.0803 | 4.2 | 1.7433 / 49.23 | element 6 |
| 12 | -19.8642 | d12 | air | asphere |
| 13 | -47.3887 | 3.5 | 1.68893 / 31.16 | element 7, asphere |
| 14 | -22.3994 | 3.65 | air | asphere |
| 15 | -9.9448 | 1 | 1.8042 / 46.51 | element 8 |
| 16 | -60.3571 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -8.655E-05 | 1.8608E-06 | -8.357E-08 | 1.2265E-09 |
| 12 | 4.2908 | 1.9201E-04 | 1.8515E-06 | -1.1336E-08 | 3.3262E-10 |
| 13 | -1.2248 | 1.2619E-04 | 1.4326E-06 | -1.9855E-08 | -3.3942E-11 |
| 14 | 0 | 5.1695E-05 | 1.6501E-06 | -3.3607E-10 | -1.9424E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.2 | mm | 0.101 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.3969 | mm | 0.0296 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 38 | mm | 0.152 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 17.8411 | mm | 0.0714 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 50 | mm | 0.2 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 26.5514 | mm | 0.106 | printed | lens table of Example 2 in text.md |
| f_4 | focal length | position 4 | 66.5 | mm | 0.266 | printed | lens table of Example 2 in text.md |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 36.6863 | mm | 0.147 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
