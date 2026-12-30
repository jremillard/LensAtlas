# Miniature camera lens, 3 elements, 4.501 mm, f/4

- lens: US7035023B2/example-10
- source: US7035023B2
- example: Example 10, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.501
- f_number: 4
- half_field_deg: 35.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Canon Kabushiki Kaisha from the patent "Lens system". It has 3 elements
and 6 aspheric surfaces. The focal length is 4.501 mm at f/4, with a half field of 35.4 degrees.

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
| 2 | 2.842 | 1.25 | 1.583126 / 59.4 | element 1, asphere |
| 3 | -1.083 | 0.28 | air | asphere |
| 4 | -0.764 | 1 | 1.81474 / 37 | element 2, asphere |
| 5 | -6.085 | 0.33 | air | asphere |
| 6 | 1.796 | 1.5 | 1.49171 / 57.4 | element 3, asphere |
| 7 | 24.414 | 0.5 | air | asphere |
| 8 | infinity | 0.75 | 1.51633 / 64.1 |  |
| 9 | infinity | 0.941846 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 4.23811 | -8.89097E-02 | 5.72772E-02 | -4.39155E-01 | 3.67743E-01 |
| 3 | -4.42579 | -2.30878E-01 | 2.11768E-01 | -3.36818E-01 | 1.81188E-01 |
| 4 | -2.81268 | -5.24869E-02 | 1.1361E-01 | -2.7695E-01 | 2.11041E-01 |
| 5 | -27.2034 | 4.2788E-02 | 9.38861E-03 | -9.57823E-03 | 3.25755E-03 |
| 6 | -6.21575 | -1.63149E-04 | -3.48201E-04 | -2.91717E-04 | 3.59434E-05 |
| 7 | 14.4403 | 7.55552E-04 | -2.15347E-03 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.501 | mm | 0.018 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
