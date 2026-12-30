# Zoom lens, 6 elements, 5.16 to 27.83 mm, f/3.5 to 7.1

- lens: US8861093B2/example-4
- source: US8861093B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.16 to 27.83
- f_number: 3.5 to 7.1
- half_field_deg: 32.18 to 7.93
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with the same". It has 6 elements and 7 aspheric surfaces. The focal length is 5.16 to 27.83 mm at
f/3.5 to 7.1, with a half field of 32.18 to 7.93 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.49 behind surface 2, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 5.16 | 3.5 | 32.18 | 16.71 | 3.94 | 2.75 |
| 2 | 10.83 | 5.5 | 19.69 | 6.38 | 9.41 | 2.54 |
| 3 | 27.83 | 7.1 | 7.93 | 0.61 | 24.99 | 2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -48.511 | 0.7 | 1.88202 / 37.2 | element 1, asphere |
| 2 | 8.016 | 0.98 | air | asphere |
| 3 | 10.412 | 1.45 | 2.14352 / 17.8 | element 2 |
| 4 | 18.94 | d4 | air |  |
| 5 | 6.663 | 1.26 | 1.85135 / 40.1 | element 3, asphere |
| 6 | -480.964 | 0.1 | air | asphere |
| 7 | 6.245 | 1.3 | 1.85135 / 40.1 | element 4, asphere |
| 8 | -29.629 | 0.4 | 1.84666 / 23.8 | element 5 |
| 9 | 3.771 | 1.05 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 45.533 | 1.25 | 1.88202 / 37.2 | element 6, asphere |
| 12 | -28.426 | d12 | air | asphere |
| 13 | infinity | 1.2 | 1.51633 / 64.1 |  |
| 14 | infinity | 0.78 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 1.42472E-04 | 5.97863E-06 | -2.37081E-07 | 3.47991E-09 | -2.25759E-11 |
| 2 | -0.70307 | 1.89888E-04 | 2.35345E-05 | -1.02266E-06 | 3.01242E-08 | -4.31911E-10 |
| 5 | 0.746357 | -6.34087E-04 | 5.47762E-05 | -1.0491E-05 | -8.70046E-08 | 0 |
| 6 | 20903.8 | -1.3872E-04 | -2.32421E-05 | -4.01514E-06 | 0 | 0 |
| 7 | -1.1161 | 2.89608E-04 | -1.16973E-04 | 9.31385E-06 | 0 | 0 |
| 11 | -417.513 | 2.5423E-04 | -2.03919E-05 | 2.16527E-07 | 0 | 0 |
| 12 | 4.15534 | -9.99102E-05 | -4.64186E-06 | -5.65051E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.16 | mm | 0.0206 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.78 | mm | 0.006 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 10.83 | mm | 0.0433 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 27.83 | mm | 0.111 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
