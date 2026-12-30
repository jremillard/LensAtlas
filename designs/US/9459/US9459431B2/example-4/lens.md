# Telephoto lens, 4 elements, 2.143 mm, f/4

- lens: US9459431B2/example-4
- source: US9459431B2
- example: Example 4, in text.md
- type: telephoto lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.143
- f_number: 4
- half_field_deg: 4
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by KONICA MINOLTA, INC. from the patent "Wide angle lens, imaging optical device
and digital equipment". It has 4 elements and 6 aspheric surfaces. The focal length is 2.143 mm at
f/4, with a half field of 4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.7029 | 0.8 | 1.53048 / 55.7 | element 1, asphere |
| 2 | 1.3 | 0.8381 | air | asphere |
| 3 | 3.0477 | 0.8 | 1.53048 / 55.7 | element 2, asphere |
| 4 | infinity | 1.1191 | 1.53048 / 55.7 | element 3 |
| 5 | -10.0905 | 0.2 | air | asphere |
| 6 | 1.1157 | 0.8 | 1.632 / 23.4 | element 4, asphere |
| 7 | 2.5697 | 1.4996 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -14.9419 | -2.4E-03 | -9.9E-04 | 2.66E-04 | -1.72E-05 | 3.21E-07 |
| 2 | -1.83341 | -1.1497E-01 | -5.83E-02 | 8.3155E-02 | -3.196E-02 | 4.5E-03 |
| 3 | 1.898637 | -8.031E-02 | -9.174E-02 | 3.43568E-01 | -3.077E-01 | -5.43E-08 |
| 5 | -11.8189 | -1.00824E+00 | 1.112719E+00 | -4.6846E-01 | 3.5767E-02 | -4.63E-09 |
| 6 | -9.5851 | -1.6071E-01 | -3.623E-02 | 8.5141E-02 | -2.716E-02 | 1.21E-03 |
| 7 | -1.0394 | -2.758E-02 | -3.682E-02 | 1.7381E-02 | -3.07E-03 | 1.51E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.143 | mm | 0.00857 | printed | lens table of Example 4 in text.md |
| f_element1 | focal length of element 1 in air |  | -5.885 | mm | 0.0471 | printed | lens table of Example 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 1.4996 | mm | 0.006 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
