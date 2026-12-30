# Zoom lens, 11 elements, 1 mm, f/4

- lens: US4196968A/example-4
- source: US4196968A
- example: Example 4, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 4
- half_field_deg: 47.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Wide angle zoom lens system". It
has 11 elements and one aspheric surface. The focal length is 1 mm at f/4, with a half field of 47.3
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.0586 behind surface 10, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 47.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.5388 | 0.2441 | 1.48749 / 70.1 | element 1 |
| 2 | 6.5644 | 0.0049 | air |  |
| 3 | 1.6844 | 0.0879 | 1.804 / 46.6 | element 2, asphere |
| 4 | 0.6835 | 0.415 | air |  |
| 5 | -9.7648 | 0.0732 | 1.804 / 46.6 | element 3 |
| 6 | 1.2853 | 0.1992 | air |  |
| 7 | 1.3068 | 0.1367 | 1.80518 / 25.4 | element 4 |
| 8 | 3.8921 | 0.5273 | air |  |
| 9 | 6.6455 | 0.2529 | 1.834 / 37.2 | element 5 |
| 10 | -2.7428 | 0.127 | air |  |
| 11 | 1.6557 | 0.1499 | 1.834 / 37.2 | element 6 |
| 12 | 27.9064 | 0.0859 | air |  |
| 13 | -0.9111 | 0.1445 | 1.84666 / 23.9 | element 7 |
| 14 | -1.662 | 0.0327 | air |  |
| 15 | -2.4266 | 0.1108 | 1.50048 / 65.9 | element 8 |
| 16 | -1.1002 | 0.0273 | air |  |
| 17 | -16.1119 | 0.1382 | 1.84666 / 23.9 | element 9 |
| 18 | 1.4403 | 0.0923 | air |  |
| 19 | -5.2884 | 0.1465 | 1.50048 / 65.9 | element 10 |
| 20 | -0.9789 | 0.0049 | air |  |
| 21 | 4.5065 | 0.1465 | 1.51821 / 65 | element 11 |
| 22 | -2.2867 | 1.805955 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 4.09896E-02 | 5.93034E-03 | -1.67327E-02 | 1.57683E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 21 is printed as -4.5065 and taken as 4.5065. As
  printed, the focal length does not follow from the table. A program tried every single wrong
  digit, lost sign and shifted decimal point. This is the change that gives the printed focal length
  and the sharpest picture.
