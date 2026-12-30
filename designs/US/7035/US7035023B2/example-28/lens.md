# Miniature camera lens, 3 elements, 4.3 mm, f/4

- lens: US7035023B2/example-28
- source: US7035023B2
- example: Example 28, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.3
- f_number: 4
- half_field_deg: 29.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Canon Kabushiki Kaisha from the patent "Lens system". It has 3 elements
and 5 aspheric surfaces. The focal length is 4.3 mm at f/4, with a half field of 29.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.05 | air | stop |
| 2 | 3.3 | 1.3 | 1.63246 / 63.8 | element 1, asphere |
| 3 | -1.8 | 0.35 | air | asphere |
| 4 | -0.698 | 0.9 | 1.6932 / 33.7 | element 2, asphere |
| 5 | -1.969 | 0.2 | air | asphere |
| 6 | 2.209 | 1.3 | 1.49171 / 57.4 | element 3, asphere |
| 7 | 10.171 | 0.93 | air |  |
| 8 | infinity | 0.75 | 1.51633 / 64.1 |  |
| 9 | infinity | 0.855229 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 1.36328 | -2.91573E-02 | -9.0662E-02 | 3.22022E-01 | -4.48135E-01 |
| 3 | -7.34566 | -2.15741E-01 | 1.4133E-01 | -6.44475E-02 | -5.39275E-02 |
| 4 | -1.86401 | -8.36802E-02 | 2.31629E-01 | -1.24118E-01 | -1.06237E-01 |
| 5 | -4.37845 | 5.12446E-02 | 1.43519E-02 | 3.29615E-03 | -5.41625E-03 |
| 6 | -3.48784 | 3.68468E-03 | -3.39763E-03 | 1.61815E-03 | -2.44196E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.3 | mm | 0.051 | printed | lens table of Example 28 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
