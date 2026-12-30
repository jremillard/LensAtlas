# Miniature camera lens, 3 elements, 3.7 mm, f/4

- lens: US7035023B2/example-16
- source: US7035023B2
- example: Example 16, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.7
- f_number: 4
- half_field_deg: 33.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Canon Kabushiki Kaisha from the patent "Lens system". It has 3 elements
and 6 aspheric surfaces. The focal length is 3.7 mm at f/4, with a half field of 33.5 degrees.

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
- Half field: 33.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.47 | air | stop |
| 2 | 2.364 | 1.45 | 1.58913 / 61.3 | element 1, asphere |
| 3 | -1.041 | 0.18 | air | asphere |
| 4 | -0.658 | 0.8 | 1.81474 / 37 | element 2, asphere |
| 5 | -4.29 | 0.3 | air | asphere |
| 6 | 1.107 | 1.1 | 1.58313 / 59.5 | element 3, asphere |
| 7 | 2.255 | 1.6 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0.990592 | -2.25054E-02 | -4.54899E-02 | 4.63515E-02 | -4.69035E-02 |
| 3 | -7.09828 | -2.54234E-01 | 1.06505E-01 | 2.98728E-02 | -3.67516E-02 |
| 4 | -3.93497 | -3.12939E-01 | 3.62234E-01 | -1.57703E-01 | 2.19663E-02 |
| 5 | 1.41211 | -5.14026E-02 | 8.20506E-02 | -2.41747E-02 | 3.73633E-03 |
| 6 | -4.37315 | -2.50635E-02 | -7.73309E-04 | 1.34337E-03 | -4.33101E-04 |
| 7 | -0.822941 | -6.01651E-02 | 9.12086E-03 | -1.39839E-03 | 3.10504E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.7 | mm | 0.051 | printed | lens table of Example 16 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
