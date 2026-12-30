# Miniature camera lens, 3 elements, 4.5 mm, f/4

- lens: US7035023B2/example-7
- source: US7035023B2
- example: Example 7, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.5
- f_number: 4
- half_field_deg: 35.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Canon Kabushiki Kaisha from the patent "Lens system". It has 3 elements
and 5 aspheric surfaces. The focal length is 4.5 mm at f/4, with a half field of 35.4 degrees.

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
- Half field: 35.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.05 | air | stop |
| 2 | 3.845 | 1.3 | 1.49171 / 57.4 | element 1, asphere |
| 3 | -1.187 | 0.45 | air | asphere |
| 4 | -0.668 | 1 | 1.58306 / 30.2 | element 2, asphere |
| 5 | -2.931 | 0.27 | air | asphere |
| 6 | 1.695 | 1.45 | 1.49171 / 57.4 | element 3, asphere |
| 7 | 5.54 | 0.5 | air | conic |
| 8 | infinity | 0.75 | 1.51633 / 64.1 |  |
| 9 | infinity | 1.021073 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 11.5337 | -8.57102E-02 | 4.08806E-02 | -4.04333E-01 | 3.80692E-01 |
| 3 | -4.47773 | -2.8143E-01 | 2.437E-01 | -2.19842E-01 | 7.15971E-02 |
| 4 | -1.94984 | -7.92771E-02 | 1.90049E-01 | -1.90377E-01 | 8.24546E-02 |
| 5 | -3.3598 | 2.24381E-02 | 3.06595E-02 | -1.34054E-02 | 2.19811E-03 |
| 6 | -5.72559 | 5.29837E-03 | -3.20106E-04 | 5.79967E-05 | -2.83865E-06 |
| 7 | -23.5691 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5 | mm | 0.051 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the term A10 of surface 4 as 8.24.546e-02. It is taken as 8.24546E-02.
