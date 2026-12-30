# Miniature camera lens, 4 elements, 4.7 mm

- lens: US7206143B2/example-7
- source: US7206143B2
- example: Example 7, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.7
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Image-formation optical system, and
imaging system incorporating the same". It has 4 elements and 6 aspheric surfaces. The focal length
is 4.7 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.15 | air | stop |
| 2 | 5.2266 | 1.2201 | 1.6779 / 50.72 | element 1, asphere |
| 3 | -1.8052 | 0.2 | air |  |
| 4 | -1.4786 | 0.6 | 1.6727 / 32.1 | element 2, asphere |
| 5 | 33.7345 | 0.2093 | air |  |
| 6 | 86.4611 | 0.85 | 1.62299 / 58.16 | element 3, asphere |
| 7 | -5.1116 | 0.4982 | air | asphere |
| 8 | 2.2029 | 0.8724 | 1.63854 / 55.38 | element 4, asphere |
| 9 | 1.9068 | 1.5 | air | asphere |
| 10 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 11 | infinity | 0.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -8.0552 | -2.2916E-02 | -1.2521E-02 | -1.494E-02 | 0 |
| 4 | 0 | 6.632E-02 | 2.0831E-02 | 9.3086E-03 | 0 |
| 6 | 0 | 2.8798E-02 | -3.2131E-03 | -1.9396E-03 | 0 |
| 7 | 1.991 | -1.0405E-03 | 2.6707E-02 | -5.066E-03 | 0 |
| 8 | -6.0203 | -3.3787E-02 | -4.0427E-03 | 2.9E-03 | -3.3624E-04 |
| 9 | -3.411 | -4.2925E-02 | 5.3809E-03 | -2.953E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.7 | mm | 0.051 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
