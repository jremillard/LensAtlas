# Wide-angle lens, 7 elements, 2.2 mm, f/2.06

- lens: US10845575B2/example-2
- source: US10845575B2
- example: Example 2, in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.2
- f_number: 2.06
- half_field_deg: 94
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system".
It has 7 elements and 10 aspheric surfaces. The focal length is 2.2 mm at f/2.06, with a half field
of 94 degrees.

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
- Half field: 94.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.0632 | 1.26 | 1.7725 / 49.6 | element 1 |
| 2 | 3.17 | 2.2102 | air |  |
| 3 | -73.9693 | 0.7 | 1.6204 / 60.3 | element 2 |
| 4 | 2.9163 | 0.5551 | air |  |
| 5 | 4.3464 | 2 | 1.632 / 23 | element 3, asphere |
| 6 | -32.2432 | 0.2 | air | asphere |
| 7 | -21.4317 | 0.8 | 1.632 / 23 | element 4, asphere |
| 8 | 11.6389 | 0.2008 | air | asphere |
| 9 | infinity | 0.2 | air | stop |
| 10 | 9.855 | 2.6 | 1.4971 / 81.5 | element 5, asphere |
| 11 | -3.1499 | 0.11 | air | asphere |
| 12 | 4.721 | 3.0489 | 1.5311 / 55.7 | element 6, asphere |
| 13 | -4.65 | 0.1 | air | asphere |
| 14 | -4.25 | 0.95 | 1.632 / 23 | element 7, asphere |
| 15 | -32.2039 | 1.1415 | air | asphere |
| 16 | infinity | 0.8 | 1.5167 / 64.1 |  |
| 17 | infinity | 1.4878 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 5 | 0.157622 | 6.202E-03 | -2.6E-04 |
| 6 | 0 | 1.27E-02 | 3.46E-04 |
| 7 | 0 | -5.17E-03 | 0 |
| 8 | 0 | 1.24E-04 | 0 |
| 10 | 15 | 9.688E-03 | -1.38E-03 |
| 11 | -1.44397 | -2.85E-03 | 2.69E-04 |
| 12 | -4.84012 | 3.132E-03 | -2.7E-04 |
| 13 | 0.225957 | -1.954E-02 | 4.597E-03 |
| 14 | 0.905192 | 7.5E-04 | 1.9E-04 |
| 15 | 61.64189 | 1.8517E-02 | -3.26E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.2 | mm | 0.051 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
