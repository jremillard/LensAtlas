# Telephoto lens, 7 elements, 1.232 mm, f/2

- lens: US11467374B2/example-2
- source: US11467374B2
- example: Example 2, in text.md
- type: telephoto lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.232
- f_number: 2
- half_field_deg: 5
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Fixed
focal length lens system and camera". It has 7 elements and 8 aspheric surfaces. The focal length is
1.232 mm at f/2, with a half field of 5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 5.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.755 | 0.8008 | 1.8042 / 46.5 | element 1 |
| 2 | 6.0193 | 1.953 | air |  |
| 3 | 1.2352 | 0.8048 | 1.53345 / 55.6 | element 2, asphere |
| 4 | 0.577 | 2.8316 | air | asphere |
| 5 | -3.01 | 1.3 | 1.65521 / 21.1 | element 3, asphere |
| 6 | -2.4303 | 0.7254 | air | asphere |
| 7 | infinity | 0.1635 | air | stop |
| 8 | 8.5595 | 1.6899 | 1.618 / 63.4 | element 4 |
| 9 | -3.0016 | 0.206 | air |  |
| 10 | -45.0858 | 0.7096 | 1.65521 / 21.1 | element 5, asphere |
| 11 | 1.9966 | 0.005 | 1.56732 / 42.8 | element 6, asphere |
| 12 | 1.9966 | 2.753 | 1.53345 / 55.6 | element 7, asphere |
| 13 | -2.5644 | 1.3345 | air | asphere |
| 14 | infinity | 0.7 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.125 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -3.38512 | -8.56969E-03 | 6.50484E-04 | -1.82788E-05 | 2.37224E-07 | 0 | 0 |
| 4 | -1.62065 | -5.98907E-02 | 2.04501E-01 | -1.6769E-01 | 6.80561E-02 | -1.38447E-02 | 1.13096E-03 |
| 5 | -1.24462 | -2.03006E-02 | -4.85181E-03 | 3.26609E-03 | -3.7653E-04 | -1.34352E-05 | 3.038E-21 |
| 6 | -2.04524 | -1.44863E-02 | 1.58581E-03 | 4.29263E-04 | -9.99592E-05 | 2.89897E-06 | 3.03833E-21 |
| 10 | 152.248 | 1.15687E-02 | -1.80186E-02 | 6.04657E-03 | -6.90061E-04 | -1.53566E-05 | 3.06297E-21 |
| 11 | -0.574019 | 1.23485E-01 | -8.14068E-02 | 2.27592E-02 | -2.62791E-03 | 5.60507E-05 | 3.03185E-21 |
| 12 | -0.574019 | 1.23485E-01 | -8.14068E-02 | 2.27592E-02 | -2.62791E-03 | 5.60507E-05 | 3.03185E-21 |
| 13 | -9.86338 | -3.02532E-02 | 7.3075E-03 | -1.01697E-03 | 7.00083E-05 | -4.38237E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.2315 | mm | 0.006 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
