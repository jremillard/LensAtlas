# Zoom lens, 6 elements, 5.13 to 30 mm, f/3.63 to 7.1

- lens: US8861093B2/example-3
- source: US8861093B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.13 to 30
- f_number: 3.63 to 7.1
- half_field_deg: 32.98 to 7.36
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with the same". It has 6 elements and 5 aspheric surfaces. The focal length is 5.13 to 30 mm at
f/3.63 to 7.1, with a half field of 32.98 to 7.36 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.595 behind surface 2, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 5.13 | 3.63 | 32.98 | 16.71 | 3.94 | 2.75 |
| 2 | 16.42 | 5.5 | 13.28 | 3.16 | 14.72 | 2.32 |
| 3 | 30 | 7.1 | 7.36 | 0.33 | 26.96 | 2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -94.563 | 0.7 | 1.84954 / 40.1 | element 1, asphere |
| 2 | 7.54 | 1.19 | air | asphere |
| 3 | 8.586 | 1.45 | 2.00272 / 19.3 | element 2 |
| 4 | 13.178 | d4 | air |  |
| 5 | 6.302 | 1.26 | 1.6968 / 55.5 | element 3, asphere |
| 6 | -129.551 | 0.1 | air | asphere |
| 7 | 8.966 | 1.95 | 1.85135 / 40.1 | element 4, asphere |
| 8 | -5.729 | 0.36 | 1.69895 / 30.1 | element 5 |
| 9 | 3.847 | 1.05 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 58.203 | 1.5 | 1.6968 / 55.5 | element 6 |
| 12 | -17.689 | d12 | air |  |
| 13 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 14 | infinity | 0.77 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 1.40761E-04 | 6.45121E-06 | -2.46671E-07 | 3.4303E-09 | -2.18708E-11 |
| 2 | -0.0135886 | 1.11873E-04 | 1.71606E-05 | -6.23979E-07 | 1.9695E-08 | -3.80446E-10 |
| 5 | 0.93572 | -7.55875E-04 | 3.49405E-05 | -1.0202E-06 | -8.70046E-08 | 0 |
| 6 | -507.561 | 7.39165E-04 | 1.55692E-05 | -1.22381E-06 | 0 | 0 |
| 7 | 0.802453 | -8.79521E-05 | -5.20097E-05 | -1.7697E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.13 | mm | 0.0205 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.77 | mm | 0.0081 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 16.42 | mm | 0.0657 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 30 | mm | 0.12 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
