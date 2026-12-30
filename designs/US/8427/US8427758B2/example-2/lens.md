# Zoom lens, 7 elements, 4.08 to 31.3 mm, f/3.21 to 6.67

- lens: US8427758B2/example-2
- source: US8427758B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.08 to 31.3
- f_number: 3.21 to 6.67
- half_field_deg: 48.95 to 7.01
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus using the
same". It has 7 elements and 9 aspheric surfaces. The focal length is 4.08 to 31.3 mm at f/3.21 to
6.67, with a half field of 48.95 to 7.01 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 4.08 | 3.21 | 48.955 | 21.86 | 2.7 | 1.3 | 4.26 |
| 2 | 11.29 | 5.17 | 18.15 | 7.46 | 4.71 | 8.22 | 4.66 |
| 3 | 31.3 | 6.67 | 7.015 | 1.7 | 11.03 | 16.09 | 1.3 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -39.538 | 0.6 | 1.7432 / 49.34 | element 1, asphere |
| 2 | 6.071 | 1.3 | air | asphere |
| 3 | 9.203 | 1.73 | 2.00129 / 20.64 | element 2, asphere |
| 4 | 14.389 | d4 | air | asphere |
| 5 | infinity | 0.1 | air | stop |
| 6 | 5.623 | 1.56 | 1.8061 / 40.92 | element 3, asphere |
| 7 | 10.05 | 0.4 | 1.84666 / 23.78 | element 4 |
| 8 | 5.185 | 0.44 | air |  |
| 9 | 5.868 | 2.23 | 1.497 / 81.54 | element 5, asphere |
| 10 | -11.739 | d10 | air | asphere |
| 11 | 24.038 | 0.6 | 1.53071 / 55.69 | element 6 |
| 12 | 5.534 | d12 | air | asphere |
| 13 | 302.806 | 2.25 | 1.53071 / 55.69 | element 7 |
| 14 | -7.885 | d14 | air | asphere |
| 15 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.5 | air |  |
| 17 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.54412E-04 | -6.0677E-06 | 7.485E-08 | -4.45E-10 |
| 2 | -1.247 | 4.0885E-05 | 2.11073E-05 | -3.23402E-07 | 0 |
| 3 | 0 | -2.28624E-04 | 0 | 0 | 0 |
| 4 | 0 | 1.22707E-05 | -1.73667E-05 | 4.35113E-07 | -4.37631E-09 |
| 6 | -0.285 | 2.29129E-04 | -1.51407E-05 | 5.51813E-07 | 0 |
| 9 | -0.954 | -6.73859E-04 | 3.07853E-05 | 0 | 0 |
| 10 | 0 | 5.18933E-05 | 1.77375E-06 | 8.82455E-07 | 0 |
| 12 | 0 | 4.60787E-04 | 1.14881E-05 | 0 | 0 |
| 14 | 0 | 5.61312E-04 | -9.25884E-06 | 1.727E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.08 | mm | 0.0163 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.65 | mm | 0.0226 | printed | lens table of Example 2 in text.md |
| ih_1 | image height of the chief ray, magnitude | 48.955 deg, position 1 | 3.84 | mm | 0.0768 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 11.29 | mm | 0.0452 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 6.06 | mm | 0.0242 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 31.3 | mm | 0.125 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 2.7 | mm | 0.051 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
